#!/usr/bin/env python3
"""Сохранить ответ server-list ping в JSON (для превью и отчёта)."""
import json
import os
import sys
from importlib.machinery import SourceFileLoader

here = os.path.dirname(os.path.abspath(__file__))
ping = SourceFileLoader("ping", os.path.join(here, "ping.py")).load_module()

out = sys.argv[1] if len(sys.argv) > 1 else "status.json"
data = ping.wait_and_ping("127.0.0.1", 25565, wait=60)
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("status ->", out)
