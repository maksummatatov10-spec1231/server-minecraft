# Правки по логу запуска

- `server.properties` server-ip=0.0.0.0 → server-ip= — слушать все интерфейсы, а не один адрес
- `server.properties` max-tick-time=60000 → max-tick-time=-1 — не убивать сервер Watchdog'ом на долгой загрузке чанков
- `plugins/PlugManX/config.yml` showPaperWarning: true → showPaperWarning: false — предупреждение «you're running on paper» в консоли
- `plugins/BruhFunUtils/config.yml` добавлен `stashfortune: false` — модуль требует приватную библиотеку Hikari, которой нет в сборке
- `plugins/Essentials/config.yml` disabled-commands ['kit', 'kits'] → [] — из-за них Essentials падал с Index -1 (алиасы команд)
