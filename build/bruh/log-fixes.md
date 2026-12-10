# Правки по логу запуска

- `server.properties` require-resource-pack=true → require-resource-pack=false — обязательный ресурспак с внешнего хостинга блокирует вход
- `server.properties` resource-pack=https\://www.dropbox.com/scl/fi/angw7vsk77zkcgvbeiwwz/FunTime-resource-pack-free-winter.zip?rlkey\=uc6jleokjbr3z57659zas1vub&st\=1z9vb3iu&dl\=1 → resource-pack= — ссылка на ресурспак с Dropbox недоступна — клиент висит на входе
- `config/paper-global.yml` `proxies.enabled: true → false` — velocity-форвардинг включён без прокси — прямой вход клиента невозможен (именно это давало lost connection: Disconnected)
- `plugins/bStats/config.yml` создан — телеметрия bStats: на загрузке плагины ходят в сеть и поднимают рефлексию
- `bukkit.yml` `generator: TerraformGenerator → generator: null` — генератор падал на чанках с «zip file closed» (ChunkTaskScheduler ERROR)
