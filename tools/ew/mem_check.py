#!/usr/bin/env python3
"""Проверка, что сервер реально живёт на 1–2 ГБ: heap + RSS + GC после старта.

    python3 tools/ew/mem_check.py <корень сборки> --heap 1536 --out отчёт.md

Зачем: «оптимизировали» на глаз — не доказательство. Скрипт:
1. поднимает сервер собранным `start.sh` (тот же heap, что получит игрок);
2. ждёт `Done`, даёт серверу поработать, снимает RSS процесса (это то, что
   реально съест слабый ПК), а не только размер Java-heap;
3. просит у JVM `jcmd` гистограмму/GC, разбирает строки о памяти из лога;
4. пишет вердикт: «влезает» / «на грани» / «не влезает».

Коды выхода: 0 — влезает, 1 — не влезает, 2 — сервер не поднялся.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import signal
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def rss_mb(pid: int) -> float:
    """RSS процесса в МБ (Linux: /proc/PID/status → VmRSS)."""
    try:
        with open(f"/proc/{pid}/status", encoding="utf-8") as f:
            for line in f:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1]) / 1024
    except OSError:
        return 0.0
    return 0.0


def children(pid: int) -> list[int]:
    out = []
    try:
        for task in os.listdir(f"/proc/{pid}/task"):
            try:
                with open(f"/proc/{pid}/task/{task}/children", encoding="utf-8") as f:
                    out.extend(int(x) for x in f.read().split())
            except OSError:
                continue
    except OSError:
        pass
    return out


def thread_count(pid: int) -> int:
    try:
        return len(os.listdir(f"/proc/{pid}/task"))
    except OSError:
        return 0


def threads_rss_mb(pid: int) -> float:
    """Сколько RSS занимают стеки потоков (8 МБ виртуально, но RSS реальный).

    У сборки из 86 плагинов потоков много и они заметно съедают память вне heap.
    """
    total = 0
    try:
        for task in os.listdir(f"/proc/{pid}/task"):
            with open(f"/proc/{pid}/task/{task}/statm", encoding="utf-8") as f:
                # rss в страницах
                total += int(f.read().split()[1]) * 4096
    except OSError:
        return 0.0
    return total / 1048576


def tree_rss_mb(pid: int) -> float:
    """RSS самого сервера и его дочерних процессов (без двойного счёта)."""
    total, seen, queue = 0.0, set(), [pid]
    while queue:
        p = queue.pop()
        if p in seen:
            continue
        seen.add(p)
        total += rss_mb(p)
        queue.extend(children(p))
    return total


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--heap", type=int, default=1536)
    ap.add_argument("--wait", type=int, default=240, help="сколько ждать Done, секунд")
    ap.add_argument("--settle", type=int, default=30, help="сколько наблюдать после Done")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    root = os.path.abspath(a.root)
    sh = os.path.join(root, "start.sh")
    if not os.path.exists(sh):
        print(f"нет {sh}: сначала optimize_bruh.py", file=sys.stderr)
        return 2

    env = dict(os.environ)
    env["HEAP"] = str(a.heap)
    # поднимаем «как игрок»: тот же start.sh
    log_path = os.path.join(root, "mem-check.log")
    log = open(log_path, "w", encoding="utf-8", errors="replace")
    proc = subprocess.Popen(["bash", sh], cwd=root, stdout=log, stderr=subprocess.STDOUT,
                            env=env, preexec_fn=os.setsid)
    started = time.time()
    done = False
    peak = 0.0
    samples: list[tuple[float, float]] = []
    while time.time() - started < a.wait:
        if proc.poll() is not None:
            break
        rss = tree_rss_mb(proc.pid)
        peak = max(peak, rss)
        samples.append((round(time.time() - started), round(rss)))
        try:
            with open(log_path, encoding="utf-8", errors="replace") as f:
                if re.search(r"Done \(", f.read()):
                    done = True
                    break
        except OSError:
            pass
        time.sleep(2)

    if not done:
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except OSError:
            pass
        text = open(log_path, encoding="utf-8", errors="replace").read()[-4000:]
        report = ("# Проверка памяти\n\n"
                  f"Сервер не поднялся с heap {a.heap} МБ за {a.wait} с.\n\n```\n" + text + "\n```\n")
        if a.out:
            open(a.out, "w", encoding="utf-8").write(report)
        print(report)
        return 2

    started_done = round(time.time() - started)
    settle_peak = 0.0
    jvm = None
    java_home = os.environ.get("JAVA_HOME_21_X64") or os.environ.get("JAVA_HOME")
    if java_home:
        for cand in (os.path.join(java_home, "bin", "jcmd"),
                     os.path.join(java_home, "bin", "jstat")):
            if os.path.exists(cand) and cand.endswith("jcmd"):
                jvm = cand
    jvm_out = ""
    for _ in range(max(1, a.settle // 3)):
        rss = tree_rss_mb(proc.pid)
        settle_peak = max(settle_peak, rss)
        samples.append((round(time.time() - started), round(rss)))
        time.sleep(3)

    # сколько потоков и сколько памяти вне heap (NMT: Java Native Memory Tracking)
    nthreads = thread_count(proc.pid)
    native = ""
    if jvm:
        try:
            r = subprocess.run([jvm, str(proc.pid), "VM.native_memory", "summary"],
                               capture_output=True, text=True, timeout=60)
            raw = (r.stdout or "") + (r.stderr or "")
            keep = [ln for ln in raw.splitlines()
                    if re.search(r"Total: |Java Heap|Class|Thread|Code|GC |Compiler|Internal|"
                                 r"Symbol|Native Memory Tracking|Arena", ln)]
            native = "\n".join(keep[:14])
        except (OSError, subprocess.SubprocessError):
            pass

    # сколько heap занято по мнению самой JVM + на что он уходит
    heap_used = ""
    histogram = ""
    if jvm:
        try:
            r = subprocess.run([jvm, str(proc.pid), "GC.heap_info"], capture_output=True,
                               text=True, timeout=60)
            jvm_out = (r.stdout or r.stderr).strip()
            m = re.search(r"used\s+(\d+)K", jvm_out)
            if m:
                heap_used = f"{int(m.group(1)) / 1024:.0f} МБ"
        except (OSError, subprocess.SubprocessError):
            pass
        # гистограмма: видно, что именно занимает память (чанки, NBT, кэши плагинов)
        try:
            r = subprocess.run([jvm, str(proc.pid), "GC.class_histogram"], capture_output=True,
                               text=True, timeout=120)
            lines = (r.stdout or "").strip().splitlines()
            rows = []
            for ln in lines:
                m = re.match(r"\s*\d+:\s+(\d+)\s+(\d+)\s+(\S.*)$", ln)
                if m:
                    rows.append((int(m.group(2)), int(m.group(1)), m.group(3).strip()))
            rows.sort(reverse=True)
            histogram = "\n".join(f"{b/1048576:8.1f} МБ  {n:>8}  {name}" for b, n, name in rows[:12])
        except (OSError, subprocess.SubprocessError):
            pass

    after_peak = max((s[1] for s in samples[-5:]), default=0)
    try:
        os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        for _ in range(10):
            if proc.poll() is not None:
                break
            time.sleep(1)
        if proc.poll() is None:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
    except OSError:
        pass

    limit = int(a.heap * 1.55)  # heap + metaspace/потоки/offheap с запасом
    verdict = "влезает" if after_peak <= limit else ("на грани" if after_peak <= a.heap * 1.8 else "не влезает")

    sparse = [f"  - {t:>4} с: {r} МБ" for t, r in samples[::6]][:12]
    report = "\n".join([
        "# Проверка памяти (реальный запуск)",
        "",
        f"- heap: **{a.heap} МБ** (`start.sh`, тот же файл, что у игрока)",
        f"- сервер поднялся за: **{started_done} с**",
        f"- RSS в пике на старте: **{round(peak)} МБ**",
        f"- RSS после {a.settle} с работы: **{round(after_peak)} МБ**",
        f"- занято heap по JVM: **{heap_used or 'н/д'}**",
        f"- потоков у сервера: **{nthreads}**",
        f"- вердикт: **{verdict}** (порог {limit} МБ = heap × 1.55)",
        "",
        "## Как росла память",
        "```",
        *sparse,
        "```",
        "",
        "## Что занимает heap (топ классов)",
        "```",
        histogram or "гистограмма недоступна",
        "```",
        "",
        "## Память вне heap (Native Memory Tracking)",
        "```",
        native or "NMT недоступен (нужен флаг -XX:NativeMemoryTracking)",
        "```",
        "",
        "## JVM",
        "```",
        jvm_out[:1200] or "jcmd недоступен",
        "```",
        "",
    ])
    if a.out:
        open(a.out, "w", encoding="utf-8").write(report)
    print(report)
    return 0 if verdict != "не влезает" else 1


if __name__ == "__main__":
    sys.exit(main())
