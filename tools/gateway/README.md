# Gateway: аудит архива на раннере GitHub Actions

Песочница агента имеет доступ только к `github.com`, `pypi.org`, `registry.npmjs.org`.
Google Drive, purpurmc, Mojang, Paper, Modrinth оттуда недоступны, а коннектор Drive
не пропускает файлы больше 100 МиБ. Поэтому тяжёлая работа вынесена на раннер
GitHub Actions, у которого есть полный интернет и Java 25.

Как это работает:

1. Workflow `gateway` скачивает архив по `ARCHIVE_ID` из Google Drive.
2. Сверяет md5, распаковывает.
3. `audit.py` статически разбирает каждый jar и все конфиги.
4. В ветку коммитятся только текстовые отчёты в `gateway-out/` — бинарники в git не попадают.

Запуск: изменить `tools/gateway/trigger` и запушить.

Настройки (переменные репозитория, необязательно):
`SRV_ARCHIVE_ID`, `SRV_ARCHIVE_MD5`, `SRV_TASK` (`audit` или `fetch`).

Важно: файл в Drive должен быть доступен по ссылке («Все, у кого есть ссылка»),
иначе раннер без учётных данных владельца получит
`Cannot retrieve the public link of the file`.
