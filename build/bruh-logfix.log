# Правки по логу запуска

- `server.properties` server-ip=0.0.0.0 → server-ip= — слушать все интерфейсы, а не один адрес
- `server.properties` max-tick-time=60000 → max-tick-time=-1 — не убивать сервер Watchdog'ом на долгой загрузке чанков
- `server.properties` enforce-secure-profile=true → enforce-secure-profile=false — offline-сборка: требование подписанного профиля несовместимо с online-mode=false
- `server.properties` require-resource-pack=true → require-resource-pack=false — обязательный ресурспак с внешнего хостинга блокирует вход
- `server.properties` resource-pack=https\://www.dropbox.com/scl/fi/angw7vsk77zkcgvbeiwwz/FunTime-resource-pack-free-winter.zip?rlkey\=uc6jleokjbr3z57659zas1vub&st\=1z9vb3iu&dl\=1 → resource-pack= — ссылка на ресурспак с Dropbox недоступна — клиент висит на входе
- `plugins/PlugManX/config.yml` showPaperWarning: true → showPaperWarning: false — предупреждение «you're running on paper» в консоли
- `plugins/AuraSkills/config.yml` check_for_updates: true → check_for_updates: false — проверка обновлений AuraSkills при старте
- `plugins/DecentHolograms/config.yml` update-checker: true → update-checker: false — проверка обновлений DecentHolograms при старте
- `plugins/Essentials/config.yml` update-check: true → update-check: false — проверка обновлений Essentials при старте
- `plugins/PL-Hide/config.yml` update-notify: true → update-notify: false — уведомление об обновлении PL-Hide
- `plugins/Vault/config.yml` update-check: true → update-check: false — проверка обновлений Vault при старте
- `plugins/BruhFunCrafts/config.yml` enable-updatechecker: true → enable-updatechecker: false — проверка обновлений BruhFunCrafts при старте
- `config/paper-global.yml` enable-immediately: true → enable-immediately: false — spark не запускает фоновый профилировщик на старте (NaN в MemoryAllocationInfo)
- `config/paper-global.yml` early-warning-delay: 10000 → early-warning-delay: 120000 — Watchdog не дампит стек в первые две минуты старта (тёплая загрузка классов)
- `config/paper-global.yml` `proxies.enabled: true → false` — velocity-форвардинг включён без прокси — прямой вход клиента невозможен (именно это давало lost connection: Disconnected)
- `plugins/NBTAPI/config.yml` -> `bStats: /   enabled: false` — телеметрия NBTAPI (bStats поднимает рефлексию в главном потоке)
- `plugins/BruhFunUtils/config.yml` добавлен `stashfortune: false` — модуль требует приватную библиотеку Hikari, которой нет в сборке
- `plugins/Essentials/config.yml` disabled-commands ['kit', 'kits'] → [] — из-за них Essentials падал с Index -1 (алиасы команд)
- `plugins/GroundedGrim/database.yml` `database.enabled: true → false` — SQLite-история на старте давала ownership renewal was rejected и serverName='ChangeMe'; сами проверки это не отключает
- `bukkit.yml` `generator: TerraformGenerator → generator: null` — генератор падал на чанках с «zip file closed» (ChunkTaskScheduler ERROR)

## Итоговое состояние

  - `server-port=27148`
  - `online-mode=false`
  - `pause-when-empty-seconds=0`
  - `max-tick-time=-1`
  - `require-resource-pack=false`
  - `resource-pack=(пусто)`
  - `enforce-secure-profile=false`
  - `proxies.velocity.enabled=false`
  - `bukkit.yml генератор мира=null`
