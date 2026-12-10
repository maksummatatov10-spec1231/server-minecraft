# Ремонт jar'ов

папки plugins нет — нечего чинить

# Ремонт jar'ов

- `BruhFunUtils.jar`: нужно перенести 75 классов `ru/brikster/chatty/shaded/com/zaxxer/hikari` из `Chatty.jar`
- `BruhFunUtils.jar`: скопировано 75 классов из `Chatty.jar` (`ru/brikster/chatty/shaded/com/zaxxer/hikari` → `t/me/bruhstudio/bruhfunutils/stashfortune/libs/hikari`)
- ремонт прерван на AttributeError: 'tuple' object has no attribute 'rsplit'
- что успело примениться — в списках выше; повтори запуск

# Ремонт jar'ов

- ремонт прерван на AttributeError: 'tuple' object has no attribute 'rsplit'
- что успело примениться — в списках выше; повтори запуск

# Ремонт jar'ов

- `BruhFunUtils.jar`: нужно перенести 75 классов `ru/brikster/chatty/shaded/com/zaxxer/hikari` из `Chatty.jar`
- `BruhFunUtils.jar`: скопировано 75 классов из `Chatty.jar` (`ru/brikster/chatty/shaded/com/zaxxer/hikari` → `t/me/bruhstudio/bruhfunutils/stashfortune/libs/hikari`)
- ремонт прерван на AttributeError: 'tuple' object has no attribute 'rsplit'
- что успело примениться — в списках выше; повтори запуск

# Ремонт jar'ов

- ремонт прерван на AttributeError: 'tuple' object has no attribute 'rsplit'
- что успело примениться — в списках выше; повтори запуск

# Ремонт jar'ов

- `BruhFunUtils.jar`: нужно перенести 75 классов `ru/brikster/chatty/shaded/com/zaxxer/hikari` из `Chatty.jar`
- `BruhFunUtils.jar`: скопировано 115 классов из `Chatty.jar` (`ru/brikster/chatty/shaded/com/zaxxer/hikari` → `t/me/bruhstudio/bruhfunutils/stashfortune/libs/hikari`)
- `BruhFunUtils.jar`: классы `t/me/bruhstudio/bruhfunutils` нашлись в `BruhFunEvents.jar` — переношу внутрь и убираю `libraries: t.me.bruhstudio:bruhfunutils-libraries:1-e7f7c65b103b143c`
  перенесено классов: 40
  пересобран `BruhFunUtils.jar` (оригинал в `plugins/_backup/`)
- `BruhFunCasino.jar`: нашёл ещё 2 нужных классов в других jar (например `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class`), дополняю
  дополнено классов: 2 из `BruhFunSettings.jar`
- `BruhFunDesign.jar`: нашёл ещё 19 нужных классов в других jar (например `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class`), дополняю
  дополнено классов: 19 из `BMenu.jar`
- `BruhFunUtils.jar`: нашёл ещё 36 нужных классов в других jar (например `t/me/bruhstudio/bruhfunclan/ClansPlugin.class`), дополняю
  дополнено классов: 36 из `BruhFunClan.jar`
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BruhFunDesign.jar`)
  добавлено после переноса: 3 классов
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunCasino.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 5 классов
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSubLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/command/MenuCommands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu` → `t/me/bruhstudio/bruhfunmenu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu/command` → `t/me/bruhstudio/bruhfunmenu/menu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 269 классов
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunCharges.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  добавлено после переноса: 292 классов
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/api/BlockAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/CommandRoot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive$Category.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/RequiredNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/Effects.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/Border.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/EffectRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/Sink.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/list/Effect.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/Menus.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/BaseMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/MenuDeps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/StorageUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/VaultEconomy.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/BlockPlaceItemHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractItemHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/model/list/ItemEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/translate/TranslationService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/BlockKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/PlaceholderUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/PlayerUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunitems` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/api` → `t/me/bruhstudio/bruhfunitems/api` (из `BruhFunItems.jar`)
  `dev/aurelium/auraskills/kyori/adventure/util` → `t/me/bruhstudio/bruhfunitems/boot` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/command` → `t/me/bruhstudio/bruhfunitems/command` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/command/list/admin` → `t/me/bruhstudio/bruhfunitems/command/list/admin` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/config` → `t/me/bruhstudio/bruhfunitems/config` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunevents/config` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfuncase` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunCase.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunItems.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `AuraSkills.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunitems/config/list` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunitems/config/managed` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfuncase/animation/helper` → `t/me/bruhstudio/bruhfunitems/effect` (из `BruhFunCase.jar`)
  `t/me/bruhstudio/bruhfunitems/effect/helper` → `t/me/bruhstudio/bruhfunitems/effect/helper` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/effect/list` → `t/me/bruhstudio/bruhfunitems/effect/list` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/gui` → `t/me/bruhstudio/bruhfunitems/gui` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/gui/helper` → `t/me/bruhstudio/bruhfunitems/gui/helper` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/gui/helper` → `t/me/bruhstudio/bruhfunitems/gui/helper` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunenchantments/utils/hooks` → `t/me/bruhstudio/bruhfunitems/hook/list` (из `BruhFunEnchantments.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/list` → `t/me/bruhstudio/bruhfunitems/hook/list` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunitems/item` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/item/handler` → `t/me/bruhstudio/bruhfunitems/item/handler` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/item/helper` → `t/me/bruhstudio/bruhfunitems/item/helper` (из `BruhFunItems.jar`)
  `dev/aurelium/auraskills/common/item` → `t/me/bruhstudio/bruhfunitems/item/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunitems/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/model/list` → `t/me/bruhstudio/bruhfunitems/model/list` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/translate` → `t/me/bruhstudio/bruhfunitems/service/translate` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/util` → `t/me/bruhstudio/bruhfunitems/util` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunextrarepair/util` → `t/me/bruhstudio/bruhfunitems/util` (из `BruhFunExtraRepair.jar`)
  `dev/by1337/core/util/io` → `t/me/bruhstudio/bruhfunitems/util` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunSettings.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  добавлено после переноса: 2383 классов
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/hook/ResourcePackTracker.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 64 классов
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  добавлено после переноса: 269 классов
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunstash/BruhFunStash.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunstash/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunstash/utils/file/BasicConfiguration.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunstash` → `t/me/bruhstudio/bruhfunstash` (из `BruhFunStash.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunstash/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunstash/utils/file` → `t/me/bruhstudio/bruhfunstash/utils/file` (из `BruhFunStash.jar`)
  добавлено после переноса: 60 классов
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 68 классов
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfuncraftutil/api/CraftCompletedEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfuncraftutil/api` → `t/me/bruhstudio/bruhfuncraftutil/api` (из `BruhFunCraftUtil.jar`)
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 9 классов
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 5 классов
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 5 классов
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  добавлено после переноса: 310 классов
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext$CodecImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$Frame.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/FrameOpcode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/hook/ResourcePackTracker.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/io/FileWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuDecoder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSubLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/command/MenuCommands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/BaseSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SlotContentImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/io` → `t/me/bruhstudio/bruhfunmenu/io` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu/command` → `t/me/bruhstudio/bruhfunmenu/menu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BruhFunEnchantments.jar`)
  `t/me/bruhstudio/bruhfundesign/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunauction/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunAuction.jar`)
  добавлено после переноса: 505 классов
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 34 классов
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunloots` → `t/me/bruhstudio/bruhfunloots` (из `BruhFunLoots.jar`)
  `t/me/bruhstudio/bruhfunloots/config` → `t/me/bruhstudio/bruhfunloots/config` (из `BruhFunLoots.jar`)
  `t/me/bruhstudio/bruhfunloots/roll` → `t/me/bruhstudio/bruhfunloots/roll` (из `BruhFunLoots.jar`)
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 57 классов
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/DataManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/PlayerData.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/SellableItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/sell/AutoSellListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `dev/by1337/sync/k2v` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbuyer/data` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunbuyer/sell` → `t/me/bruhstudio/bruhfunbuyer/sell` (из `BruhFunBuyer.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunbuyer/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 57 классов
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list/Settings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list/CombatHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BlockAnimationSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BlockKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BossbarSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/ClaimSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/Coordinate.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/DragonSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EggSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EggVisualSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EventTrigger.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FireballSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FlightMode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FlightSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/Point.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/PotionSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/RewardSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/VisualSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/EndWorld.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/ModuleContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/UtilsModules.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/arenarestore/ArenaRestoreService.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunloots` → `t/me/bruhstudio/bruhfunloots` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/config` → `t/me/bruhstudio/bruhfunloots/config` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/roll` → `t/me/bruhstudio/bruhfunloots/roll` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config` (из `BruhFunBattlepass.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunitems/util` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/libs/jedis/graph/entities` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunrtp/model` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model` (из `BruhFunRTP.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunutils/module` → `t/me/bruhstudio/bruhfunutils/module` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunutils/module/arenarestore` → `t/me/bruhstudio/bruhfunutils/module/arenarestore` (из `BruhFunUtils.jar`)
  добавлено после переноса: 429 классов
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  добавлено после переноса: 4 классов
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  добавлено после переноса: 122 классов
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 5 классов
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  добавлено после переноса: 350 классов
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  добавлено после переноса: 52 классов
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 68 классов
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 4 классов
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  добавлено после переноса: 38 классов
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 6 классов
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  добавлено после переноса: 89 классов
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  добавлено после переноса: 28 классов
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/api/RaidAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Settings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/text/TextService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/MaterialUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/ShulkerUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunitems` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/api` → `t/me/bruhstudio/bruhfunitems/api` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/kyori/adventure/util` → `t/me/bruhstudio/bruhfunitems/boot` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/config` → `t/me/bruhstudio/bruhfunitems/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `AuraSkills.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunitems/config/list` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunitems/config/managed` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/list` → `t/me/bruhstudio/bruhfunitems/hook/list` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunitems/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/service/gameplay` → `t/me/bruhstudio/bruhfunitems/service/gameplay` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunstash/text` → `t/me/bruhstudio/bruhfunitems/service/text` (из `BruhFunCasino.jar`)
  `t/me/bruhstudio/bruhfunitems/util` → `t/me/bruhstudio/bruhfunitems/util` (из `BruhFunBlocks.jar`)
  `dev/by1337/core/util/io` → `t/me/bruhstudio/bruhfunitems/util` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  добавлено после переноса: 2274 классов
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 3 классов
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 52 классов
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 3 классов
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/ClansPlugin.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/configuration/ClansConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/configuration/LangConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunclan` → `t/me/bruhstudio/bruhfunclan` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/configuration` → `t/me/bruhstudio/bruhfunclan/configuration` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  добавлено после переноса: 215 классов
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunloots` → `t/me/bruhstudio/bruhfunloots` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/config` → `t/me/bruhstudio/bruhfunloots/config` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 83 классов
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/Crate.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/CrateRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/CrateService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/ConfigRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/list/ItemsConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/model/DesignItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/data/StorageService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/data/UserData.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfuncase` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/crate` → `t/me/bruhstudio/bruhfuncase/crate` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfundesign` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfundesign/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfundesign/config/list` → `t/me/bruhstudio/bruhfundesign/config/list` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/config/model` → `t/me/bruhstudio/bruhfundesign/config/model` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/data` → `t/me/bruhstudio/bruhfundesign/data` (из `BruhFunDesign.jar`)
  добавлено после переноса: 2589 классов
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/api` → `t/me/bruhstudio/bruhfunmenu/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 5 классов
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  добавлено после переноса: 230 классов
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/Placeholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/clan/glow/GlowUpdater.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/clan/glow/packet/GlowPacket.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/clan/impl/ClanImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/clan/impl/ClanManagerImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/command/AdminCommandClan.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/command/ClanChatCommand.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/command/CommandClan.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/config/ClanBannerSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/ClanSettingsConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/ClansConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/KillEntityExpConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/LangConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/PlaceBreakBlockExpConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/kolbasa0823647195.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanGlobalGlowMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanGlowMemberMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanGlowMemberSelectorMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanKickConfirmationMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanLevelBuyAcceptMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanLevelMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanMainMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanMemberMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanStorageMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/configuration/menu/ClanTradeItemMenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/database/ClanSchema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/database/ClansDao.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/database/ConnectionInfo.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/database/DaoClass.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/database/mysql/ClansDaoMySQL.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/database/sqlite/ClansDaoSQLite.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/fun/Fun.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/listener/GameListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanGlobalGlowMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanGlowMemberMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanGlowMemberSelectorMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanKickConfirmationMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanLevelMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanLvlBuyAcceptMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanMainMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanMemberMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanMenuManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanStorageMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/menu/ClanTradeResourceMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/player/impl/ClanPlayerManagerImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/storage/SqlHikariDataSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/storage/SqlStorage.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/SettingsReloadBinding.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/command/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/config/CatalogIndexSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/config/list/Settings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/database/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/database/helper/MarketDao.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/gui/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/hook/list/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/listener/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/BalanceJournal$Snapshot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/BalanceJournal.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/DeliveryService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/DraftService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/MarketService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/helper/DealExecutor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/helper/LotSweeper.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/settings/SettingsAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/storage/SqlStorage.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/config/Internal1375624908.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/config/SettingsFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlDataPaths.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlStorageException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots$StashCodec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/command/LootCommand.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/config/PoolTableSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/gui/LootMenus.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext$CodecImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$Frame.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/hook/ResourcePackTracker.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/io/FileWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuDecoder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSubLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/command/MenuCommands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/migration/commands/LegacyMenuCommands$Route.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/migration/commands/LegacyMenuCommands$Shortcut.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/BaseSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SlotContentImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlDataPaths.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlStorageException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/PlaceholderUtil.class` найден под чужим пакетом — переношу под нужное имя
  `dev/by1337/plc` → `t/me/bruhstudio/bruhfunclan` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunclan/clan/glow` → `t/me/bruhstudio/bruhfunclan/clan/glow` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/clan/glow/packet` → `t/me/bruhstudio/bruhfunclan/clan/glow/packet` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/clan/impl` → `t/me/bruhstudio/bruhfunclan/clan/impl` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/command` → `t/me/bruhstudio/bruhfunclan/command` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/config` → `t/me/bruhstudio/bruhfunclan/config` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/configuration` → `t/me/bruhstudio/bruhfunclan/configuration` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/configuration/menu` → `t/me/bruhstudio/bruhfunclan/configuration/menu` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/database` → `t/me/bruhstudio/bruhfunclan/database` (из `BruhFunClan.jar`)
  `org/h2/engine` → `t/me/bruhstudio/bruhfunclan/database` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunclan/database/mysql` → `t/me/bruhstudio/bruhfunclan/database/mysql` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/database/sqlite` → `t/me/bruhstudio/bruhfunclan/database/sqlite` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/fun` → `t/me/bruhstudio/bruhfunclan/fun` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/listener` → `t/me/bruhstudio/bruhfunclan/listener` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/menu` → `t/me/bruhstudio/bruhfunclan/menu` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunclan/player/impl` → `t/me/bruhstudio/bruhfunclan/player/impl` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunauction/storage` → `t/me/bruhstudio/bruhfunclan/storage` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/storage` → `t/me/bruhstudio/bruhfunclan/storage` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunarena` → `t/me/bruhstudio/bruhfundmarket` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfundmarket/command` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfundmarket/config` → `t/me/bruhstudio/bruhfundmarket/config` (из `BruhFunDMarket.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfundmarket/config` (из `BruhFunBattlepass.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfundmarket/config/list` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfundmarket/database` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfundmarket/database/helper` → `t/me/bruhstudio/bruhfundmarket/database/helper` (из `BruhFunDMarket.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfundmarket/gui` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfundmarket/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfundmarket/listener` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfundmarket/service` → `t/me/bruhstudio/bruhfundmarket/service` (из `BruhFunDMarket.jar`)
  `t/me/bruhstudio/bruhfundmarket/service/helper` → `t/me/bruhstudio/bruhfundmarket/service/helper` (из `BruhFunDMarket.jar`)
  `t/me/bruhstudio/bruhfunarena/settings` → `t/me/bruhstudio/bruhfundmarket/settings` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunauction/storage` → `t/me/bruhstudio/bruhfundmarket/storage` (из `BruhFunAuction.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfundmarket/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunevents/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunauction/storage` → `t/me/bruhstudio/bruhfunevents/storage` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunloots` → `t/me/bruhstudio/bruhfunloots` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/command` → `t/me/bruhstudio/bruhfunloots/command` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/config` → `t/me/bruhstudio/bruhfunloots/config` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/gui` → `t/me/bruhstudio/bruhfunloots/gui` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunmenu` → `t/me/bruhstudio/bruhfunmenu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/io` → `t/me/bruhstudio/bruhfunmenu/io` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu/command` → `t/me/bruhstudio/bruhfunmenu/menu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/migration/commands` → `t/me/bruhstudio/bruhfunmenu/migration/commands` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunauction/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunitems/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunBlocks.jar`)
  добавлено после переноса: 1413 классов
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/action/Actions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/api/StructureAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/CommandRoot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/helper/CommandDeps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive$Category.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/RequiredNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Settings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/Effects.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/EffectRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/list/Effect.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/AntiRelog.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/ArenaRestoreHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunClan.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunDungeonHook$Decision.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunDungeonHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/Orebfuscator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractItemHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractUse.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemMessages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemTags.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemYaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/AddTarget.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/ItemEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/PotionEffectEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/SoundEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/Particles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/helper/ParticleEntryParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/cooldown/CooldownService$Type.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/cooldown/CooldownService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/skin/SkinService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/sound/Sounds.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin$ItemCooldownEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin$SummonEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/BlockKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/LocationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/MaterialUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/PlayerUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunitems` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/action` → `t/me/bruhstudio/bruhfunitems/action` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/api` → `t/me/bruhstudio/bruhfunitems/api` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/kyori/adventure/util` → `t/me/bruhstudio/bruhfunitems/boot` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/command` → `t/me/bruhstudio/bruhfunitems/command` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/command/helper` → `t/me/bruhstudio/bruhfunitems/command/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/command/list/admin` → `t/me/bruhstudio/bruhfunitems/command/list/admin` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config` → `t/me/bruhstudio/bruhfunitems/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `AuraSkills.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunitems/config/list` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunitems/config/managed` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/animation/helper` → `t/me/bruhstudio/bruhfunitems/effect` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/effect/helper` → `t/me/bruhstudio/bruhfunitems/effect/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/effect/list` → `t/me/bruhstudio/bruhfunitems/effect/list` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/list` → `t/me/bruhstudio/bruhfunitems/hook/list` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunitems/item` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/item/handler` → `t/me/bruhstudio/bruhfunitems/item/handler` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/item/helper` → `t/me/bruhstudio/bruhfunitems/item/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunitems/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/model/list` → `t/me/bruhstudio/bruhfunitems/model/list` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfunitems/model/list` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunenchantments/utils` → `t/me/bruhstudio/bruhfunitems/particle` (из `BruhFunEnchantments.jar`)
  `t/me/bruhstudio/bruhfunitems/particle/helper` → `t/me/bruhstudio/bruhfunitems/particle/helper` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/cooldown` → `t/me/bruhstudio/bruhfunitems/service/cooldown` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/gameplay` → `t/me/bruhstudio/bruhfunitems/service/gameplay` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/skin` → `t/me/bruhstudio/bruhfunitems/service/skin` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunbuyer/util` → `t/me/bruhstudio/bruhfunitems/service/sound` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunitems/skin/list` → `t/me/bruhstudio/bruhfunitems/skin/list` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/util` → `t/me/bruhstudio/bruhfunitems/util` (из `BruhFunBlocks.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunitems/util` (из `AntiRelog.jar`)
  `dev/by1337/core/util/io` → `t/me/bruhstudio/bruhfunitems/util` (из `BLibV2.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  добавлено после переноса: 2468 классов
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  добавлено после переноса: 3 классов
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncase/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncase/crate/stat/OpenStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/ConfigRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/list/LootboxConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/model/Lootbox.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/data/StorageService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/data/UserData.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/item/ItemFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/lootbox/key/KeyItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/boot/Bootstrap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/item/Factory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/model/Definition.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/registry/ModifierRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/database/list/ProfileUser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/service/UserService$Gate.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/service/UserService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/api/BruhFunTalismansAPI.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/ForkModule.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/ModuleRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/bottleexp/BottleExpModule.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfuncase` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/crate/stat` → `t/me/bruhstudio/bruhfuncase/crate/stat` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfundesign` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfundesign/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfundesign/config/list` → `t/me/bruhstudio/bruhfundesign/config/list` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/config/model` → `t/me/bruhstudio/bruhfundesign/config/model` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/data` → `t/me/bruhstudio/bruhfundesign/data` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/item` → `t/me/bruhstudio/bruhfundesign/item` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/crate/key` → `t/me/bruhstudio/bruhfundesign/lootbox/key` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunitems` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/kyori/adventure/util` → `t/me/bruhstudio/bruhfunitems/boot` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunitems/item` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/item/helper` → `t/me/bruhstudio/bruhfunitems/item/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunmenu` → `t/me/bruhstudio/bruhfunmenu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `dev/by1337/core` → `t/me/bruhstudio/bruhfunmodificators/boot` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmodificators/modifier/item` → `t/me/bruhstudio/bruhfunmodificators/modifier/item` (из `BruhFunModificators.jar`)
  `dev/aurelium/auraskills/configurate/objectmapping` → `t/me/bruhstudio/bruhfunmodificators/modifier/model` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmodificators/modifier/registry` → `t/me/bruhstudio/bruhfunmodificators/modifier/registry` (из `BruhFunModificators.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunprofile` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunprofile/database/list` → `t/me/bruhstudio/bruhfunprofile/database/list` (из `BruhFunProfile.jar`)
  `t/me/bruhstudio/bruhfunprofile/service` → `t/me/bruhstudio/bruhfunprofile/service` (из `BruhFunProfile.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/user` → `t/me/bruhstudio/bruhfunprofile/service` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfuntalismans/api` → `t/me/bruhstudio/bruhfuntalismans/api` (из `BruhFunTalismans.jar`)
  `t/me/bruhstudio/bruhfunutils/module` → `t/me/bruhstudio/bruhfunutils/module` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunutils/module/bottleexp` → `t/me/bruhstudio/bruhfunutils/module/bottleexp` (из `BruhFunEvents.jar`)
  добавлено после переноса: 5558 классов
- `BruhFunSettings.jar`: версия в plugin.yml — заглушка `${project.version}`
  версия проставлена как `1.0.0`

# Ремонт jar'ов

- `BruhFunCasino.jar`: нашёл ещё 12 нужных классов в других jar (например `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class`), дополняю
  дополнено классов: 12 из `BruhFunDungeon.jar`
- `BruhFunDesign.jar`: нашёл ещё 52 нужных классов в других jar (например `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/YamlDocument.class`), дополняю
  дополнено классов: 52 из `BruhFunEnchantments.jar`
- `BruhFunUtils.jar`: нашёл ещё 94 нужных классов в других jar (например `t/me/bruhstudio/bruhfunbattlepass/database/DatabaseSettings.class`), дополняю
  дополнено классов: 94 из `BruhFunBattlepass.jar`
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BruhFunDesign.jar`)
  добавлено после переноса: 305 классов
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunauction/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunAuction.jar`)
  добавлено после переноса: 43 классов
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 305 классов
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 513 классов
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/list/Levels.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/list/Settings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/list/Statuses.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/database/list/User.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/level/LevelService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/level/RewardGranter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/ItemSpec$Attr.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/ItemSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/Reward.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/StatusDefinition.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/status/StatusService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/user/UserService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/Numbers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbuyer/data/DataManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbuyer/data/PlayerData.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbuyer/data/SellableItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbuyer/sell/AutoSellListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/config/helper/ParticleSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/config/helper/SoundSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/config/helper/Specs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/config/list/BossbarConfig$Frame.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/config/list/BossbarConfig$Preset.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/config/list/BossbarConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/item/ItemFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncase/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunenchantments/BruhFunEnchantments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunenchantments/allenchants/BruhFunBuyerLimits.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunenchantments/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunenchantments/util/kolbasa6159804732.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunenchantments/utils/Config.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunevents/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunevents/event/EventType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/completer/Completers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/scene/Scene.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/scene/Spot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/list/breaking/BreakingItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/list/breaking/BreakingItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/list/skin/PhysicalSkinItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/list/skin/SkinItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/list/tnt/TntItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/list/tnt/TntItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/model/helper/ItemEntryParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/chat/ChatInputService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/skin/SkinService$QueueChange.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/skin/SkinService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/sound/Sounds.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/tnt/TntService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/user/UserService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/skin/Skins.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunbattlepass` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunbattlepass/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunbattlepass/config` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config/list` → `t/me/bruhstudio/bruhfunbattlepass/config/list` (из `BruhFunBattlepass.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunbattlepass/config/list` (из `AntiRelog.jar`)
  `dev/aurelium/auraskills/common/user` → `t/me/bruhstudio/bruhfunbattlepass/database/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/level` → `t/me/bruhstudio/bruhfunbattlepass/level` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfunbattlepass/model` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/status` → `t/me/bruhstudio/bruhfunbattlepass/status` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/user` → `t/me/bruhstudio/bruhfunbattlepass/user` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunbattlepass/util` (из `BruhFunBattlepass.jar`)
  `dev/by1337/sync/k2v` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbuyer/data` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunbuyer/sell` → `t/me/bruhstudio/bruhfunbuyer/sell` (из `BruhFunBuyer.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunbuyer/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/config/helper` → `t/me/bruhstudio/bruhfuncase/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfuncase/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/config/list` → `t/me/bruhstudio/bruhfuncase/config/list` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/item` → `t/me/bruhstudio/bruhfuncase/item` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfuncase/util` (из `AuraSkills.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfuncase/util` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunenchantments` → `t/me/bruhstudio/bruhfunenchantments` (из `BruhFunEnchantments.jar`)
  `t/me/bruhstudio/bruhfunenchantments/allenchants` → `t/me/bruhstudio/bruhfunenchantments/allenchants` (из `BruhFunEnchantments.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunenchantments/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunenchantments/util` → `t/me/bruhstudio/bruhfunenchantments/util` (из `BruhFunEnchantments.jar`)
  `dev/by1337/sync/client/config` → `t/me/bruhstudio/bruhfunenchantments/utils` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunevents` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunevents/event` → `t/me/bruhstudio/bruhfunevents/event` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunevents/storage` (из `BruhFunArena.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunevents/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunitems/completer` → `t/me/bruhstudio/bruhfunitems/completer` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/animation/helper` → `t/me/bruhstudio/bruhfunitems/effect/scene` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/effect/scene` → `t/me/bruhstudio/bruhfunitems/effect/scene` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfundesign/hook` → `t/me/bruhstudio/bruhfunitems/hook/helper` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/breaking` → `t/me/bruhstudio/bruhfunitems/item/list/breaking` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/skin` → `t/me/bruhstudio/bruhfunitems/item/list/skin` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/tnt` → `t/me/bruhstudio/bruhfunitems/item/list/tnt` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/model/helper` → `t/me/bruhstudio/bruhfunitems/model/helper` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/chat` → `t/me/bruhstudio/bruhfunitems/service/chat` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/gameplay` → `t/me/bruhstudio/bruhfunitems/service/gameplay` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/service/skin` → `t/me/bruhstudio/bruhfunitems/service/skin` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunbuyer/util` → `t/me/bruhstudio/bruhfunitems/service/sound` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunitems/service/tnt` → `t/me/bruhstudio/bruhfunitems/service/tnt` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/user` → `t/me/bruhstudio/bruhfunitems/service/user` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/skin` → `t/me/bruhstudio/bruhfunitems/skin` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunitems/skin/list` → `t/me/bruhstudio/bruhfunitems/skin/list` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunDesign.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunDesign.jar`)
  `com/mysql/cj/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunDesign.jar`)
  добавлено после переноса: 4764 классов
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 463 классов
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  добавлено после переноса: 1054 классов
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots$StashCodec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunloots/command/LootCommand.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunloots/config/PoolTableSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunloots/gui/LootMenus.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/hook/ResourcePackTracker.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/io/FileWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuDecoder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSubLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/menu/command/MenuCommands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/BaseSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunloots` → `t/me/bruhstudio/bruhfunloots` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/command` → `t/me/bruhstudio/bruhfunloots/command` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/config` → `t/me/bruhstudio/bruhfunloots/config` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunloots/gui` → `t/me/bruhstudio/bruhfunloots/gui` (из `BruhFunDungeon.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/io` → `t/me/bruhstudio/bruhfunmenu/io` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu/command` → `t/me/bruhstudio/bruhfunmenu/menu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 513 классов
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 513 классов
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 308 классов
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 308 классов
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 308 классов
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 513 классов
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/YamlDocument$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/YamlDocument$SerializedStream.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/Comments$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/Comments$NodeType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/implementation/Section$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/implementation/Section$BlockReference.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedConstructor$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedConstructor$ConstructMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentEnum.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentSection.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentSerializable.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentString.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/DumpSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/DumpSettingsBuilder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/RepresentToNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/StreamToStringWriter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments/CommentEventsCollector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments/CommentLine.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments/CommentType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/Anchor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/ArrayStack.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/CharConstants.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/FlowStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/NonPrintableStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/SpecVersion.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/UriEncoder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/ConstructYamlNull.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/StandardConstructor$ConstructYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/StandardConstructor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructOptionalClass.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructUuidClass.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlBinary.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlJsonBool.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlJsonFloat.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlJsonInt.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/emitter/Emitter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/AliasEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/CommentEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/Event$ID.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/Event.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/ImplicitTuple.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/MappingStartEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/NodeEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/ScalarEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/SequenceStartEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/ComposerException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/Mark.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/ParserException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/ReaderException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/YamlEngineException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/YamlVersionException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes/CollectionNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes/NodeType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/Parser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingFirstKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingValueComment.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingValueCommentList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockSequenceEntryKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockSequenceEntryValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockSequenceFirstEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseDocumentContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseDocumentEnd.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseDocumentStart.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowEndComment.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingEmptyValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingFirstKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntryMappingEnd.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntryMappingKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntryMappingValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceFirstEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseImplicitDocumentStart.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseIndentlessSequenceEntryKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseIndentlessSequenceEntryValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseStreamStart.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/Production.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/VersionTagsTuple.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer/BaseRepresenter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer/StandardRepresenter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver/JsonScalarResolver.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver/ScalarResolver.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/scanner/Scanner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/scanner/ScannerImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema/Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer/AnchorGenerator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer/NumberAnchorGenerator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer/Serializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/AliasToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/AnchorToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/CommentToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/DirectiveToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/ScalarToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/TagToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/TagTuple.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/Token$ID.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/Token.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/RouteFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/implementation/MultiKeyRoute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/implementation/SingleKeyRoute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/serialization/standard/StandardSerializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/dumper/DumperSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/dumper/DumperSettings$Encoding.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/general/GeneralSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/loader/LoaderSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/updater/UpdaterSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/updater/Updater.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/conversion/ListConversions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/conversion/PrimitiveConversions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/format/Formatter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier/ListSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier/MapSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier/SetSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/config/KeyHelper.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/listener/PlayerInputListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement$2.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement$Codec$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement$Codec$2.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement$Codec$3.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement$Codec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/ConfigException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/list/Themes.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/model/ThemeSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/DocumentScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore$State.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/theme/DynamicThemes.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/util/PlaceholderUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore$Default.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore$Entry.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/block` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/block/implementation` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/implementation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/engine` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/comments` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/util` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/emitter` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/emitter` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/events` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/composer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/error` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/parser` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/reader` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/nodes` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes` (из `BMenu.jar`)
  `org/codemc/worldguardwrapper/shaded/javassist/compiler` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser` (из `AntiRelog.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/parser` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/representer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/scanner` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/scanner` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/serializer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/tokens` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens` (из `AuraSkills.jar`)
  `org/codemc/worldguardwrapper/shaded/javassist/compiler` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/route` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/route/implementation` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/implementation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/serialization/standard` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/serialization/standard` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/dumper` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/dumper` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/general` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/general` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/updater` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/updater` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/updater` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/updater` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/utils/conversion` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/conversion` (из `BMenu.jar`)
  `dev/aurelium/auraskills/kyori/adventure/text/minimessage/tag/resolver` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/format` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/utils/supplier` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu` → `t/me/bruhstudio/bruhfunmenu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/listener` → `t/me/bruhstudio/bruhfunmenu/listener` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/by1337/edsl` → `t/me/bruhstudio/bruhfunsettings/config/list` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/helper` → `t/me/bruhstudio/bruhfunsettings/hook/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/model` → `t/me/bruhstudio/bruhfunsettings/model` (из `BruhFunSettings.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunSettings.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunSettings.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunSettings.jar`)
  `t/me/bruhstudio/bruhfunitems/util` → `t/me/bruhstudio/bruhfunsettings/util` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunSettings.jar`)
  добавлено после переноса: 1895 классов
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 535 классов
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  добавлено после переноса: 893 классов
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunauction/storage/SqlPlayerDataStorage.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/BruhFunBuyerPlugin.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/clan/ClanBridge.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/config/Conf.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/config/Settings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/config/YamlStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/opt/BuyerOptHelper.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/BalanceLimit.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Sounds.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Stacks.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Text.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunauction/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunbuyer` → `t/me/bruhstudio/bruhfunbuyer` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunbuyer/clan` → `t/me/bruhstudio/bruhfunbuyer/clan` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunbuyer/config` → `t/me/bruhstudio/bruhfunbuyer/config` (из `BruhFunBuyer.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunbuyer/config` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunbuyer/opt` → `t/me/bruhstudio/bruhfunbuyer/opt` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunitems/service/sound` → `t/me/bruhstudio/bruhfunbuyer/util` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 622 классов
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/database/DatabaseSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml/YamlConfigurationLoader$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml/YamlConfigurationLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/PoolDefinition.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/QuestDefinition.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/QuestType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/Reward$Type.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/Reward.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/SoundEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/StatusDefinition.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/settings/SettingsAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/text/ProgressBar.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/text/TimeFormatter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/Durations.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/Numbers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunitems/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunitems/model/ItemSpec$Attr.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunitems/model/ItemSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/BruhFunUtils.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/config/UtilLocaleSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/fishing/FishingLoot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/AccessListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/ChorusListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/FlightGuard.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/PortalListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/monsterhunt/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/settings/ModuleSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/settings/SettingsAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/gui/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/schedule/AnnounceTask.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass/database` → `t/me/bruhstudio/bruhfunbattlepass/database` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfunbattlepass/model` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunarena/settings` → `t/me/bruhstudio/bruhfunbattlepass/settings` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunbattlepass/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/text` → `t/me/bruhstudio/bruhfunbattlepass/text` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunbattlepass/util` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunbattlepass/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunitems/compat` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunitems/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfunitems/model` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunutils` → `t/me/bruhstudio/bruhfunutils` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunutils/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunutils/config` → `t/me/bruhstudio/bruhfunutils/config` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunutils/fishing` → `t/me/bruhstudio/bruhfunutils/fishing` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/helper` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunutils/monsterhunt` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunutils/settings` → `t/me/bruhstudio/bruhfunutils/settings` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunarena/settings` → `t/me/bruhstudio/bruhfunutils/settings` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunutils/stashfortune` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/stashfortune/config` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/stashfortune/gui` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunutils/stashfortune/schedule` → `t/me/bruhstudio/bruhfunutils/stashfortune/schedule` (из `BruhFunUtils.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunutils/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 5431 классов
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 308 классов
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/util/map/HashMapLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util/map` → `t/me/bruhstudio/bruhfunmenu/util/map` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 490 классов
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 308 классов
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  добавлено после переноса: 1009 классов
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  добавлено после переноса: 1054 классов
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 513 классов
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 43 классов
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 535 классов
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 339 классов
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 513 классов
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 305 классов
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunbuyer/data/DataManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunbuyer/data/PlayerData.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunbuyer/data/SellableItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunbuyer/sell/AutoSellListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunenchantments/BruhFunEnchantments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunenchantments/allenchants/BruhFunBuyerLimits.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunenchantments/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunenchantments/util/kolbasa6159804732.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunenchantments/utils/Config.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunevents/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunevents/event/EventType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/user/UserService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunstash/BruhFunStash.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunstash/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunstash/util/Internal1759230846.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunstash/utils/file/BasicConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunstash/utils/file/ConfigValues.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRaids.jar`: `t/me/bruhstudio/sqlopt/SqlPragmaHelper.class` найден под чужим пакетом — переношу под нужное имя
  `dev/by1337/sync/k2v` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbuyer/data` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbuyer/sell` → `t/me/bruhstudio/bruhfunbuyer/sell` (из `BruhFunBlocks.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunbuyer/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunenchantments` → `t/me/bruhstudio/bruhfunenchantments` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunenchantments/allenchants` → `t/me/bruhstudio/bruhfunenchantments/allenchants` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunenchantments/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunenchantments/util` → `t/me/bruhstudio/bruhfunenchantments/util` (из `BruhFunBlocks.jar`)
  `dev/by1337/sync/client/config` → `t/me/bruhstudio/bruhfunenchantments/utils` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunevents` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunevents/event` → `t/me/bruhstudio/bruhfunevents/event` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunevents/storage` (из `BruhFunArena.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunevents/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/helper` → `t/me/bruhstudio/bruhfunitems/hook/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/user` → `t/me/bruhstudio/bruhfunitems/service/user` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunstash` → `t/me/bruhstudio/bruhfunstash` (из `BruhFunCasino.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunstash/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunstash/util` → `t/me/bruhstudio/bruhfunstash/util` (из `BruhFunCasino.jar`)
  `t/me/bruhstudio/bruhfunstash/utils/file` → `t/me/bruhstudio/bruhfunstash/utils/file` (из `BruhFunCasino.jar`)
  `t/me/bruhstudio/sqlopt` → `t/me/bruhstudio/sqlopt` (из `BruhFunAuction.jar`)
  добавлено после переноса: 2781 классов
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 305 классов
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 536 классов
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 305 классов
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfuncraftutil/api/CraftCompletedEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/factory/fixer/ItemFixer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfuncraftutil/api` → `t/me/bruhstudio/bruhfuncraftutil/api` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory/fixer` → `t/me/bruhstudio/bruhfunmenu/factory/fixer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  добавлено после переноса: 155 классов
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/animation/util/AnimationUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuFilePostprocessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa2810567394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/BreakableConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/ConditionalHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/FirstMatchHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/MenuEventHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/input/PlayerNumberInput.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TimingScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer$TracerDepth.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/random/WeightedItemSelector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotVariant.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/OnTickComponent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/CashedYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/dfu/kolbasa8702159346.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation/util` → `t/me/bruhstudio/bruhfunmenu/animation/util` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmenu/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler` → `t/me/bruhstudio/bruhfunmenu/handler` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/input` → `t/me/bruhstudio/bruhfunmenu/handler/input` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/random` → `t/me/bruhstudio/bruhfunmenu/random` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/registry` → `t/me/bruhstudio/bruhfunmenu/registry` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml/dfu` → `t/me/bruhstudio/bruhfunmenu/yaml/dfu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  добавлено после переноса: 520 классов
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/helper/SoundSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/helper/YamlFile.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/gui/MenuRoute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/block/implementation/Section.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/lootbox/animation/RewardVisual.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/prefix/PrefixRanks.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/util/Internal2061975348.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunevents/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunevents/event/EventType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/animation/AnimationManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/ConfigRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/SettingsFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/helper/SoundSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/helper/Specs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/helper/YamlFile.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/list/MessagesConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/config/list/SettingsConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/database/Database.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/item/ItemFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/prize/PrizeTable.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/YamlConfigurationLoader$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/YamlConfigurationLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunitems/settings/SettingsAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunSub.jar`: `t/me/bruhstudio/sqlopt/SqlPragmaHelper.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfundesign/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfundesign/config/helper` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/config/helper` → `t/me/bruhstudio/bruhfundesign/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfundesign/gui` → `t/me/bruhstudio/bruhfundesign/gui` (из `BruhFunDesign.jar`)
  `dev/aurelium/auraskills/querz/mca` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/block/implementation` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfundesign/lootbox/animation` → `t/me/bruhstudio/bruhfundesign/lootbox/animation` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/prefix` → `t/me/bruhstudio/bruhfundesign/prefix` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/util` → `t/me/bruhstudio/bruhfundesign/util` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunevents` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunevents/event` → `t/me/bruhstudio/bruhfunevents/event` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunevents/storage` (из `BruhFunArena.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunevents/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/animation` → `t/me/bruhstudio/bruhfunitems/config/helper/animation` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/config/list` → `t/me/bruhstudio/bruhfunitems/config/helper/config/list` (из `BruhFunBlocks.jar`)
  `org/h2/engine` → `t/me/bruhstudio/bruhfunitems/config/helper/database` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/item` → `t/me/bruhstudio/bruhfunitems/config/helper/item` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/prize` → `t/me/bruhstudio/bruhfunitems/config/helper/prize` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunitems/config/helper/storage` (из `BruhFunArena.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunitems/libs/configurate` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml` → `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunarena/settings` → `t/me/bruhstudio/bruhfunitems/settings` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `dev/aurelium/auraskills/slate/menu` → `t/me/bruhstudio/bruhfunmenu/loader` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/menu` → `t/me/bruhstudio/bruhfunmenu/menu` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `t/me/bruhstudio/sqlopt` → `t/me/bruhstudio/sqlopt` (из `BruhFunAuction.jar`)
  добавлено после переноса: 4712 классов
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/config/MenuLayoutSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/config` → `t/me/bruhstudio/bruhfunmenu/config` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 308 классов
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/StrictConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  добавлено после переноса: 339 классов
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/helper/NodeUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/AbstractConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/CommentedConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationOptions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationVisitor$Safe.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationVisitor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader/AbstractConfigurationLoader$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader/AbstractConfigurationLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader/CommentHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader/CommentHandlers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader/ParsingException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/serialize/ScalarSerializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/serialize/Scalars.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/serialize/SerializationException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/util/Types.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/util/UnmodifiableCollections.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml/ConfigurateYaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml/NodeStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml/YamlConfigurationLoader$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/geantyref/TypeFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/geantyref/TypeToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/HikariConfigMXBean.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/pool/HikariPool$PoolInitializationException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/pool/HikariPool.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/util/PropertyElf.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/util/UtilityElf.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/settings/SettingsMenus.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/settings/kolbasa7695324180.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/storage/SqlDataPaths.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/storage/SqlDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/storage/SqlFiles$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/storage/SqlSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/storage/SqlStorage.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/TextUtil$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/kolbasa2067154983.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/theme/SharedClanMenuTheme$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/theme/SharedClanMenuTheme$Decoration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/theme/SharedClanMenuTheme$View.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/SpecVersion.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/YamlVersionException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema/JsonSchema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/serialization/standard/StandardSerializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/general/GeneralSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/general/GeneralSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/general/GeneralSettings$KeyFormat.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/utils/supplier/ListSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/utils/supplier/MapSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/utils/supplier/SetSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/model/SoundEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/YamlDocument$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/YamlDocument$SerializedStream.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/Comments$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/Comments$NodeType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/implementation/Section$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/implementation/Section$BlockReference.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedConstructor$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedConstructor$ConstructMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentEnum.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentSection.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentSerializable.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine/ExtendedRepresenter$RepresentString.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/DumpSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/DumpSettingsBuilder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/RepresentToNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api/StreamToStringWriter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments/CommentEventsCollector.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments/CommentLine.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments/CommentType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/Anchor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/ArrayStack.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/CharConstants.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/FlowStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/NonPrintableStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/SpecVersion.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common/UriEncoder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/ConstructYamlNull.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/StandardConstructor$ConstructYamlMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/StandardConstructor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructOptionalClass.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructUuidClass.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlBinary.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlJsonBool.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlJsonFloat.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json/ConstructYamlJsonInt.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/emitter/Emitter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/AliasEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/CommentEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/Event$ID.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/Event.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/ImplicitTuple.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/MappingStartEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/NodeEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/ScalarEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events/SequenceStartEvent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/ComposerException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/Mark.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/ParserException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/ReaderException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/YamlEngineException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions/YamlVersionException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes/CollectionNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes/NodeType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/Parser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingFirstKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingValueComment.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockMappingValueCommentList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockSequenceEntryKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockSequenceEntryValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseBlockSequenceFirstEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseDocumentContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseDocumentEnd.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseDocumentStart.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowEndComment.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingEmptyValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingFirstKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowMappingValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntryMappingEnd.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntryMappingKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceEntryMappingValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseFlowSequenceFirstEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseImplicitDocumentStart.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseIndentlessSequenceEntryKey.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseIndentlessSequenceEntryValue.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/ParserImpl$ParseStreamStart.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/Production.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser/VersionTagsTuple.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer/BaseRepresenter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer/StandardRepresenter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver/JsonScalarResolver.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver/ScalarResolver.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/scanner/Scanner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/scanner/ScannerImpl.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema/Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer/AnchorGenerator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer/NumberAnchorGenerator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer/Serializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/AliasToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/AnchorToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/CommentToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/DirectiveToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/ScalarToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/TagToken.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/TagTuple.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/Token$ID.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens/Token.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/RouteFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/implementation/MultiKeyRoute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/implementation/SingleKeyRoute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/serialization/standard/StandardSerializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/dumper/DumperSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/dumper/DumperSettings$Encoding.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/general/GeneralSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/loader/LoaderSettings$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/updater/UpdaterSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/updater/Updater.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/conversion/ListConversions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/conversion/PrimitiveConversions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/format/Formatter.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier/ListSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier/MapSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier/SetSupplier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/boot/Bootstrap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/boot/EventsModules.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/NodeUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/AbstractConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/CommentedConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationOptions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationVisitor$Safe.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationVisitor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/loader/AbstractConfigurationLoader$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/loader/AbstractConfigurationLoader.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/loader/CommentHandler.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/loader/CommentHandlers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/loader/ParsingException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/serialize/ScalarSerializer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/serialize/Scalars.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/serialize/SerializationException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/util/Types.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/util/UnmodifiableCollections.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/NodeStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/YamlConfigurationLoader$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/DumperOptions$FlowStyle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/DumperOptions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/LoaderOptions.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/constructor/Constructor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/representer/Representer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/settings/SettingsMenus.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/settings/kolbasa7695324180.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunitems/util/Numbers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/ConfigException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/list/Themes.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/model/ThemeSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/DocumentScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore$1.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore$State.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/theme/DynamicThemes.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore$Default.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore$Entry.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunbattlepass/config/helper` → `t/me/bruhstudio/bruhfunbattlepass/config/helper` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/loader` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/kyori/adventure/text/minimessage` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/loader` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/serialize` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/serialize` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/util` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/util` (из `AuraSkills.jar`)
  `META-INF/versions/10/dev/aurelium/auraskills/configurate/util` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate/yaml` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/yaml` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/geantyref` → `t/me/bruhstudio/bruhfunbattlepass/libs/geantyref` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/hikari` → `t/me/bruhstudio/bruhfunbattlepass/libs/hikari` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/hikari/pool` → `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/pool` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/hikari/util` → `t/me/bruhstudio/bruhfunbattlepass/libs/hikari/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/settings` → `t/me/bruhstudio/bruhfunbattlepass/settings` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunbattlepass/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunbattlepass/util` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunclan/theme` → `t/me/bruhstudio/bruhfunclan/theme` (из `BruhFunClan.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/serialization/standard` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/serialization/standard` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/general` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/settings/general` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/utils/supplier` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/utils/supplier` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfundmarket/model` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/block` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/block/implementation` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/block/implementation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/engine` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/engine` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/api` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/comments` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/comments` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/util` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/common` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/constructor/json` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/emitter` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/emitter` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/events` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/events` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/composer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/error` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/parser` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/reader` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/exceptions` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/nodes` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/nodes` (из `BMenu.jar`)
  `org/codemc/worldguardwrapper/shaded/javassist/compiler` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser` (из `AntiRelog.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/parser` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/parser` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/representer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/representer` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/resolver` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/scanner` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/scanner` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/schema` (из `BMenu.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/serializer` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/serializer` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/tokens` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens` (из `AuraSkills.jar`)
  `org/codemc/worldguardwrapper/shaded/javassist/compiler` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/libs/org/snakeyaml/engine/v2/tokens` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/route` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/route/implementation` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/route/implementation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/serialization/standard` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/serialization/standard` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/dumper` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/dumper` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/general` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/general` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/updater` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/settings/updater` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/updater` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/updater` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/utils/conversion` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/conversion` (из `BMenu.jar`)
  `dev/aurelium/auraskills/kyori/adventure/text/minimessage/tag/resolver` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/format` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/utils/supplier` → `t/me/bruhstudio/bruhfunenchantments/bootstrapconfig/libs/boostedyaml/utils/supplier` (из `BMenu.jar`)
  `dev/by1337/core` → `t/me/bruhstudio/bruhfunevents/boot` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunevents/boot` → `t/me/bruhstudio/bruhfunevents/boot` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunitems/libs/configurate` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/loader` → `t/me/bruhstudio/bruhfunitems/libs/configurate/loader` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/kyori/adventure/text/minimessage` → `t/me/bruhstudio/bruhfunitems/libs/configurate/loader` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/serialize` → `t/me/bruhstudio/bruhfunitems/libs/configurate/serialize` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/util` → `t/me/bruhstudio/bruhfunitems/libs/configurate/util` (из `AuraSkills.jar`)
  `META-INF/versions/10/dev/aurelium/auraskills/configurate/util` → `t/me/bruhstudio/bruhfunitems/libs/configurate/util` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml` → `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/constructor` → `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/constructor` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml/representer` → `t/me/bruhstudio/bruhfunitems/libs/configurate/yaml/internal/snakeyaml/representer` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/settings` → `t/me/bruhstudio/bruhfunitems/settings` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunitems/util` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/by1337/edsl` → `t/me/bruhstudio/bruhfunsettings/config/list` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/helper` → `t/me/bruhstudio/bruhfunsettings/hook/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/model` → `t/me/bruhstudio/bruhfunsettings/model` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunDesign.jar`)
  добавлено после переноса: 4549 классов
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbattlepass/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/helper/NodeUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/ItemSpec$Attr.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/ItemSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbattlepass/util/Numbers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/BruhFunBuyerPlugin.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/config/Conf.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/data/DataManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/data/MaterialsData.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/data/PlayerData.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/data/SellableItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/sell/AutoSellListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Messages.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunenchantments/BruhFunEnchantments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunenchantments/allenchants/BruhFunBuyerLimits.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunenchantments/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunenchantments/config/EnchantConfigManager.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunenchantments/util/kolbasa6159804732.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunenchantments/utils/Config.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunevents/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunevents/event/EventType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/completer/Completers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/scene/Scene.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/scene/Spot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/list/breaking/BreakingItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/list/breaking/BreakingItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/list/skin/PhysicalSkinItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/list/skin/SkinItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/list/tnt/TntItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/list/tnt/TntItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/helper/ItemEntryParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/list/ParticleEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/list/ParticleShape.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/text/TextService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/tnt/TntService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/user/UserService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/Skins.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/kolbasa9574063218.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/CommandRunner.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/Commands.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/PlayerContext.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentParamsMap.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/command/argument/ArgumentSlots.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/factory/kolbasa8537946120.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/handler/trace/EventTracer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/hook/VaultHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/hook/kolbasa0516278394.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/inventory/BukkitInventory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuDecoder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/PlaceholderResolverList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/requirement/Requirement.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuilderSource.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/util/StringWatcher.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser$MathFormatException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/util/math/FastExpressionParser.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml$Opened.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/helper/Yaml.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/hook/list/PlaceholderHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry$Renderer.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/setting/config/SettingsRegistry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/storage/PlayerPreferenceStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ExplicitParameters.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/theme/ThemePlaceholders.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/value/ValueStore.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWeapons.jar`: `t/me/bruhstudio/sqlopt/SqlPragmaHelper.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunbattlepass/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config/helper` → `t/me/bruhstudio/bruhfunbattlepass/config/helper` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfunbattlepass/model` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/util` → `t/me/bruhstudio/bruhfunbattlepass/util` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbuyer` → `t/me/bruhstudio/bruhfunbuyer` (из `BruhFunBuyer.jar`)
  `t/me/bruhstudio/bruhfunbuyer/config` → `t/me/bruhstudio/bruhfunbuyer/config` (из `BruhFunBuyer.jar`)
  `dev/by1337/sync/k2v` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbuyer/data` → `t/me/bruhstudio/bruhfunbuyer/data` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbuyer/sell` → `t/me/bruhstudio/bruhfunbuyer/sell` (из `BruhFunBlocks.jar`)
  `ru/leymooo/antirelog/config` → `t/me/bruhstudio/bruhfunbuyer/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunenchantments` → `t/me/bruhstudio/bruhfunenchantments` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunenchantments/allenchants` → `t/me/bruhstudio/bruhfunenchantments/allenchants` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunenchantments/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunenchantments/config` → `t/me/bruhstudio/bruhfunenchantments/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunenchantments/util` → `t/me/bruhstudio/bruhfunenchantments/util` (из `BruhFunBlocks.jar`)
  `dev/by1337/sync/client/config` → `t/me/bruhstudio/bruhfunenchantments/utils` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunevents` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunevents/event` → `t/me/bruhstudio/bruhfunevents/event` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunevents/storage` (из `BruhFunArena.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunevents/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunitems/completer` → `t/me/bruhstudio/bruhfunitems/completer` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/animation/helper` → `t/me/bruhstudio/bruhfunitems/effect/scene` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/effect/scene` → `t/me/bruhstudio/bruhfunitems/effect/scene` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/helper` → `t/me/bruhstudio/bruhfunitems/hook/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/breaking` → `t/me/bruhstudio/bruhfunitems/item/list/breaking` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/skin` → `t/me/bruhstudio/bruhfunitems/item/list/skin` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/tnt` → `t/me/bruhstudio/bruhfunitems/item/list/tnt` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/model/helper` → `t/me/bruhstudio/bruhfunitems/model/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/particle/list` → `t/me/bruhstudio/bruhfunitems/particle/list` (из `BruhFunItems.jar`)
  `t/me/bruhstudio/bruhfunstash/text` → `t/me/bruhstudio/bruhfunitems/service/text` (из `BruhFunCasino.jar`)
  `t/me/bruhstudio/bruhfunitems/service/tnt` → `t/me/bruhstudio/bruhfunitems/service/tnt` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/user` → `t/me/bruhstudio/bruhfunitems/service/user` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/skin` → `t/me/bruhstudio/bruhfunitems/skin` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunmenu/animation` → `t/me/bruhstudio/bruhfunmenu/animation` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command` → `t/me/bruhstudio/bruhfunmenu/command` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/command/argument` → `t/me/bruhstudio/bruhfunmenu/command/argument` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/factory` → `t/me/bruhstudio/bruhfunmenu/factory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/handler/trace` → `t/me/bruhstudio/bruhfunmenu/handler/trace` (из `BMenu.jar`)
  `dev/aurelium/auraskills/bukkit/hooks` → `t/me/bruhstudio/bruhfunmenu/hook` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunmenu/hook` → `t/me/bruhstudio/bruhfunmenu/hook` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/inventory` → `t/me/bruhstudio/bruhfunmenu/inventory` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/loader` → `t/me/bruhstudio/bruhfunmenu/loader` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/placeholder` → `t/me/bruhstudio/bruhfunmenu/placeholder` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/requirement` → `t/me/bruhstudio/bruhfunmenu/requirement` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot` → `t/me/bruhstudio/bruhfunmenu/slot` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/component` → `t/me/bruhstudio/bruhfunmenu/slot/component` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/slot/impl` → `t/me/bruhstudio/bruhfunmenu/slot/impl` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmenu/util` → `t/me/bruhstudio/bruhfunmenu/util` (из `BMenu.jar`)
  `dev/by1337/core/util/math` → `t/me/bruhstudio/bruhfunmenu/util/math` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/yaml` → `t/me/bruhstudio/bruhfunmenu/yaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/helper` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/configurate/yaml/internal/snakeyaml` → `t/me/bruhstudio/bruhfunsettings/config/helper` (из `AuraSkills.jar`)
  `dev/aurelium/auraskills/common/hooks` → `t/me/bruhstudio/bruhfunsettings/hook/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/setting/config` → `t/me/bruhstudio/bruhfunsettings/setting/config` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunsettings/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/theme` → `t/me/bruhstudio/bruhfunsettings/theme` (из `BruhFunBlocks.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/value` → `t/me/bruhstudio/bruhfunsettings/value` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/sqlopt` → `t/me/bruhstudio/sqlopt` (из `BruhFunAuction.jar`)
  добавлено после переноса: 3542 классов
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/Yaml11Schema.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/YamlDocument.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader/LoaderSettings.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` → `t/me/bruhstudio/bruhfunsettings/libs/boostedyaml/settings/loader` (из `BMenu.jar`)
  добавлено после переноса: 305 классов
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/config/list/Statuses.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/database/list/User.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/database/list/UserDao.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/libs/configurate/ConfigurationNode.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/ItemSpec$Attr.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/ItemSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunbattlepass/model/StatusDefinition.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/helper/SoundSpec.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/helper/Values.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/helper/YamlFile.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/gui/MenuRoute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/block/implementation/Section.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/lootbox/animation/RewardVisual.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/prefix/PrefixRanks.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/util/Internal2061975348.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunevents/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunevents/event/EventType.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/crate/Crate.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/database/Database.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/hook/PapiHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/item/ItemFactory.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/util/Internal8134062957.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/list/breaking/BreakingItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/list/breaking/BreakingItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/list/skin/PhysicalSkinItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/list/skin/SkinItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/list/tnt/TntItem.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/list/tnt/TntItemConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/service/tnt/TntService.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/util/Duration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/config/list/Covers$State.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/config/list/Covers.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/config/list/Ranks.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/database/helper/ProfileDao.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/hook/list/Clans.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/hook/list/Essentials.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/hook/list/LuckPerms.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$ActionBar.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$ActionBarTitle.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$BossBar$Builder.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$BossBar$Builder1_9_To_1_15.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$BossBar.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$Chat.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$TabList.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet$Title.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion/ViaFacet.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/model/ActionEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/model/Cover.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/model/ItemView.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/model/Rank.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/model/StatEntry.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/BruhFunTalismans.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/enums/EffectSlot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/enums/TalismanModifier.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/others/LoadAttribute.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/others/Talisman.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/others/TalismanEffect.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/utils/LocalUtils.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/utils/NbtUtils.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/BruhFunUtils.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/compat/PersistentKeys.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/config/UtilLocaleSync.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/fishing/FishingLoot.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/helper/ReflectionAccessor.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list/RegionHook.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/AccessListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/ChorusListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/FlightGuard.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list/PortalListener.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/monsterhunt/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/settings/ModuleSettings.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/settings/SettingsAccess.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/Main.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/config/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/gui/Register.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/stashfortune/schedule/AnnounceTask.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/storage/SqlFiles.class` найден под чужим пакетом — переношу под нужное имя
- `BruhFunWinter.jar`: `t/me/bruhstudio/sqlopt/SqlPragmaHelper.class` найден под чужим пакетом — переношу под нужное имя
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunbattlepass/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunbattlepass/config` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config/list` → `t/me/bruhstudio/bruhfunbattlepass/config/list` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/common/user` → `t/me/bruhstudio/bruhfunbattlepass/database/list` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/database/list` → `t/me/bruhstudio/bruhfunbattlepass/database/list` (из `BruhFunBattlepass.jar`)
  `dev/aurelium/auraskills/configurate` → `t/me/bruhstudio/bruhfunbattlepass/libs/configurate` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/model` → `t/me/bruhstudio/bruhfunbattlepass/model` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfuncharges/api` → `t/me/bruhstudio/bruhfuncharges/api` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfundesign/config/helper` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/acf/annotation` → `t/me/bruhstudio/bruhfundesign/config/helper` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/config/helper` → `t/me/bruhstudio/bruhfundesign/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfundesign/gui` → `t/me/bruhstudio/bruhfundesign/gui` (из `BruhFunDesign.jar`)
  `dev/aurelium/auraskills/querz/mca` → `t/me/bruhstudio/bruhfundesign/libs/boostedyaml/block/implementation` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfundesign/lootbox/animation` → `t/me/bruhstudio/bruhfundesign/lootbox/animation` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/prefix` → `t/me/bruhstudio/bruhfundesign/prefix` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfundesign/util` → `t/me/bruhstudio/bruhfundesign/util` (из `BruhFunDesign.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunevents` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunevents/event` → `t/me/bruhstudio/bruhfunevents/event` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunevents/storage` (из `BruhFunArena.jar`)
  `ru/leymooo/antirelog/util` → `t/me/bruhstudio/bruhfunevents/util` (из `AntiRelog.jar`)
  `t/me/bruhstudio/bruhfunitems/api` → `t/me/bruhstudio/bruhfunitems/api` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper` → `t/me/bruhstudio/bruhfunitems/config/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/crate` → `t/me/bruhstudio/bruhfunitems/config/helper/crate` (из `BruhFunBlocks.jar`)
  `org/h2/engine` → `t/me/bruhstudio/bruhfunitems/config/helper/database` (из `BruhFunAuction.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/hook` → `t/me/bruhstudio/bruhfunitems/config/helper/hook` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/item` → `t/me/bruhstudio/bruhfunitems/config/helper/item` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunitems/config/helper/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunitems/config/helper/util` → `t/me/bruhstudio/bruhfunitems/config/helper/util` (из `BruhFunBlocks.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunitems/config/helper/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunitems/config/managed` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/breaking` → `t/me/bruhstudio/bruhfunitems/item/list/breaking` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/skin` → `t/me/bruhstudio/bruhfunitems/item/list/skin` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/item/list/tnt` → `t/me/bruhstudio/bruhfunitems/item/list/tnt` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunitems/service/tnt` → `t/me/bruhstudio/bruhfunitems/service/tnt` (из `BruhFunBlocks.jar`)
  `dev/by1337/core/util/io` → `t/me/bruhstudio/bruhfunitems/util` (из `BLibV2.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunmodificators/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunmodificators/util` → `t/me/bruhstudio/bruhfunmodificators/util` (из `BruhFunModificators.jar`)
  `t/me/bruhstudio/bruhfunprofile/config/list` → `t/me/bruhstudio/bruhfunprofile/config/list` (из `BruhFunProfile.jar`)
  `t/me/bruhstudio/bruhfunprofile/database/helper` → `t/me/bruhstudio/bruhfunprofile/database/helper` (из `BruhFunProfile.jar`)
  `t/me/bruhstudio/bruhfunprofile/hook/list` → `t/me/bruhstudio/bruhfunprofile/hook/list` (из `BruhFunProfile.jar`)
  `dev/aurelium/auraskills/kyori/adventure/platform/viaversion` → `t/me/bruhstudio/bruhfunprofile/libs/kyori/adventure/platform/viaversion` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfunprofile/model` → `t/me/bruhstudio/bruhfunprofile/model` (из `BruhFunProfile.jar`)
  `t/me/bruhstudio/bruhfundmarket/model` → `t/me/bruhstudio/bruhfunprofile/model` (из `BruhFunDMarket.jar`)
  `t/me/bruhstudio/bruhfunsettings/api` → `t/me/bruhstudio/bruhfunsettings/api` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/api` → `t/me/bruhstudio/bruhfunsettings/config/api` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunsettings/config/bridge` → `t/me/bruhstudio/bruhfunsettings/config/bridge` (из `BMenu.jar`)
  `dev/by1337/yaml` → `t/me/bruhstudio/bruhfunsettings/util` (из `BLibV2.jar`)
  `dev/aurelium/auraskills/common/util/text` → `t/me/bruhstudio/bruhfunsettings/util` (из `AuraSkills.jar`)
  `t/me/bruhstudio/bruhfuntalismans` → `t/me/bruhstudio/bruhfuntalismans` (из `BruhFunTalismans.jar`)
  `t/me/bruhstudio/bruhfuntalismans/enums` → `t/me/bruhstudio/bruhfuntalismans/enums` (из `BruhFunTalismans.jar`)
  `t/me/bruhstudio/bruhfuntalismans/others` → `t/me/bruhstudio/bruhfuntalismans/others` (из `BruhFunTalismans.jar`)
  `t/me/bruhstudio/bruhfuntalismans/utils` → `t/me/bruhstudio/bruhfuntalismans/utils` (из `BruhFunTalismans.jar`)
  `t/me/bruhstudio/bruhfunutils` → `t/me/bruhstudio/bruhfunutils` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunmenu/compat` → `t/me/bruhstudio/bruhfunutils/compat` (из `BMenu.jar`)
  `t/me/bruhstudio/bruhfunutils/config` → `t/me/bruhstudio/bruhfunutils/config` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunutils/fishing` → `t/me/bruhstudio/bruhfunutils/fishing` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunitems/hook/helper` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/helper` (из `BruhFunBlocks.jar`)
  `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list` → `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/listener/list` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunutils/monsterhunt` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunutils/settings` → `t/me/bruhstudio/bruhfunutils/settings` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunarena/settings` → `t/me/bruhstudio/bruhfunutils/settings` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/bruhfunbattlepass` → `t/me/bruhstudio/bruhfunutils/stashfortune` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/stashfortune/config` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunbattlepass/config` → `t/me/bruhstudio/bruhfunutils/stashfortune/gui` (из `BruhFunBattlepass.jar`)
  `t/me/bruhstudio/bruhfunutils/stashfortune/schedule` → `t/me/bruhstudio/bruhfunutils/stashfortune/schedule` (из `BruhFunEvents.jar`)
  `t/me/bruhstudio/bruhfunsettings/storage` → `t/me/bruhstudio/bruhfunutils/storage` (из `BruhFunArena.jar`)
  `t/me/bruhstudio/sqlopt` → `t/me/bruhstudio/sqlopt` (из `BruhFunAuction.jar`)
  добавлено после переноса: 8289 классов

# Ремонт jar'ов

- `BruhFunUtils.jar`: нужно перенести 75 классов `ru/brikster/chatty/shaded/com/zaxxer/hikari` из `Chatty.jar`
- `BruhFunUtils.jar`: скопировано 115 классов из `Chatty.jar` (`ru/brikster/chatty/shaded/com/zaxxer/hikari` → `t/me/bruhstudio/bruhfunutils/stashfortune/libs/hikari`)
- `BruhFunUtils.jar`: классы `t/me/bruhstudio/bruhfunutils` нашлись в `BruhFunEvents.jar` — переношу внутрь и убираю `libraries: t.me.bruhstudio:bruhfunutils-libraries:1-e7f7c65b103b143c`
  перенесено классов: 40
  пересобран `BruhFunUtils.jar` (оригинал в `plugins/_backup/`)
- `BruhFunCasino.jar`: ссылается на 2 классов, которых нет внутри (например `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class`) — они есть в других jar сборки; копирование между плагинами не делаю, чтобы не сломать инициализацию
- `BruhFunDesign.jar`: ссылается на 19 классов, которых нет внутри (например `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class`) — они есть в других jar сборки; копирование между плагинами не делаю, чтобы не сломать инициализацию
- `BruhFunUtils.jar`: ссылается на 36 классов, которых нет внутри (например `t/me/bruhstudio/bruhfunclan/ClansPlugin.class`) — они есть в других jar сборки; копирование между плагинами не делаю, чтобы не сломать инициализацию
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSubLoader.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/command/MenuCommands.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/api/BlockAccess.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/CommandRoot.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive$Category.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` лежит в `BruhFunEvents.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/RequiredNode.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/Effects.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/Border.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/EffectRegistry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/Sink.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/list/Effect.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/Menus.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/BaseMenu.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/MenuDeps.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/StorageUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/VaultEconomy.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/BlockPlaceItemHandler.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractItemHandler.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemRegistry.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/model/list/ItemEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/translate/TranslationService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/BlockKey.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/PlaceholderUtil.class` лежит в `BruhFunExtraRepair.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/PlayerUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/hook/ResourcePackTracker.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunstash/utils/ItemUtil.class` лежит в `BruhFunCraftUtil.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfuncraftutil/api/CraftCompletedEvent.class` лежит в `BruhFunCraftUtil.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/DataManager.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/PlayerData.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/SellableItem.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/sell/AutoSellListener.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/Register.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list/Settings.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/Register.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list/CombatHook.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BlockAnimationSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BlockKey.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BossbarSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/ClaimSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/Coordinate.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/DragonSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EggSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EggVisualSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EventTrigger.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FireballSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FlightMode.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FlightSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/Point.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/PotionSpec.class` лежит в `BruhFunRTP.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/RewardSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/VisualSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/util/Failures.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/EndWorld.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/ModuleContext.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/UtilsModules.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/arenarestore/ArenaRestoreService.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/api/RaidAccess.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` лежит в `BruhFunEvents.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Settings.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/text/TextService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/MaterialUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/ShulkerUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/ClansPlugin.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/configuration/ClansConfig.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/configuration/LangConfig.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/Crate.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/CrateRegistry.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/CrateService.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/ConfigRegistry.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/list/ItemsConfig.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/model/DesignItem.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/data/StorageService.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/data/UserData.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/ClansPlugin.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/ExchangeService.class` лежит в `BruhFunDMarket.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/compat/PersistentKeys.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/config/VisualValues.class` лежит в `BruhFunDungeon.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/migration/commands/LegacyMenuCommands.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/GameplayPreferences$Flag.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/GameplayPreferences.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlYamlConfiguration.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/action/Actions.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/api/StructureAccess.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/CommandRoot.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/helper/CommandDeps.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive$Category.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` лежит в `BruhFunEvents.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/RequiredNode.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Settings.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/Effects.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/EffectRegistry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/list/Effect.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/AntiRelog.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/ArenaRestoreHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunClan.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunDungeonHook$Decision.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunDungeonHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/Orebfuscator.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractItemHandler.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractUse.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemMessages.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemTags.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemYaml.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/AddTarget.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/ItemEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/PotionEffectEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/SoundEntry.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/Particles.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/helper/ParticleEntryParser.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/cooldown/CooldownService$Type.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/cooldown/CooldownService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/skin/SkinService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/sound/Sounds.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin$ItemCooldownEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin$SummonEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/BlockKey.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/Failures.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/LocationUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/MaterialUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/PlayerUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncase/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncase/crate/stat/OpenStore.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/ConfigRegistry.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/list/LootboxConfig.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/model/Lootbox.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/data/StorageService.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/data/UserData.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/item/ItemFactory.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/lootbox/key/KeyItem.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/boot/Bootstrap.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/item/Factory.class` лежит в `BruhFunModificators.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/model/Definition.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/registry/ModifierRegistry.class` лежит в `BruhFunModificators.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/database/list/ProfileUser.class` лежит в `BruhFunProfile.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/service/UserService$Gate.class` лежит в `BruhFunProfile.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/service/UserService.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/api/BruhFunTalismansAPI.class` лежит в `BruhFunTalismans.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/ForkModule.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/ModuleRegistry.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/bottleexp/BottleExpModule.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: версия в plugin.yml — заглушка `${project.version}`
  версия проставлена как `1.0.0`

# Ремонт jar'ов

- `BruhFunCasino.jar`: ссылается на 2 классов, которых нет внутри (например `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class`) — они есть в других jar сборки; копирование между плагинами не делаю, чтобы не сломать инициализацию
- `BruhFunDesign.jar`: ссылается на 19 классов, которых нет внутри (например `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class`) — они есть в других jar сборки; копирование между плагинами не делаю, чтобы не сломать инициализацию
- `BruhFunUtils.jar`: ссылается на 36 классов, которых нет внутри (например `t/me/bruhstudio/bruhfunclan/ClansPlugin.class`) — они есть в других jar сборки; копирование между плагинами не делаю, чтобы не сломать инициализацию
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BMenu.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunArena.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/factory/MenuCodecs.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuSubLoader.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/menu/command/MenuCommands.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunmenu/yaml/BoostedYamlMaps.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunAuction.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBattlepass.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/api/BlockAccess.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/CommandRoot.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive$Category.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` лежит в `BruhFunEvents.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/RequiredNode.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/Effects.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/Border.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/EffectRegistry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/Sink.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/effect/list/Effect.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/Menus.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/BaseMenu.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/MenuDeps.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/gui/helper/StorageUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/VaultEconomy.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/BlockPlaceItemHandler.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractItemHandler.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemRegistry.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/model/list/ItemEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/service/translate/TranslationService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/BlockKey.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/PlaceholderUtil.class` лежит в `BruhFunExtraRepair.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/PlayerUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBlocks.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/hook/ResourcePackTracker.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunBuyer.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCase.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCasino.jar`: `t/me/bruhstudio/bruhfunstash/utils/ItemUtil.class` лежит в `BruhFunCraftUtil.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCharges.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfuncraftutil/api/CraftCompletedEvent.class` лежит в `BruhFunCraftUtil.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunClan.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCraftUtil.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunCrafts.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDMarket.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunmenu/slot/component/MenuClickType.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDesign.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDuels.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunDungeon.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/DataManager.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/PlayerData.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/data/SellableItem.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/sell/AutoSellListener.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunbuyer/util/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEnchantments.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/Register.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/config/list/Settings.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/Register.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/hook/list/CombatHook.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BlockAnimationSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BlockKey.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/BossbarSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/ClaimSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/Coordinate.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/DragonSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EggSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EggVisualSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/EventTrigger.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FireballSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FlightMode.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/FlightSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/Point.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/PotionSpec.class` лежит в `BruhFunRTP.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/RewardSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/model/VisualSpec.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/internal/bruhfunend/util/Failures.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/EndWorld.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/ModuleContext.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/UtilsModules.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunEvents.jar`: `t/me/bruhstudio/bruhfunutils/module/arenarestore/ArenaRestoreService.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExchanger.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/placeholder/SimplePlaceholders.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/registry/RegistryLike.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunExtraRepair.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunGreatKits.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator$AnimatorContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/ReloadNotifications.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunItems.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLoots.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunLottery.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunMine.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunModificators.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunPotions.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunProfile.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRTP.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/api/RaidAccess.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` лежит в `BruhFunEvents.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Settings.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/service/text/TextService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/MaterialUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunitems/util/ShulkerUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRaids.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRegions.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/menu/DefaultMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunReports.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunRevise.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/ClansPlugin.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/configuration/ClansConfig.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunclan/configuration/LangConfig.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSettings.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunmenu/slot/impl/SimpleSlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunStash.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/Crate.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/CrateRegistry.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncase/crate/CrateService.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/ConfigRegistry.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/list/ItemsConfig.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/config/model/DesignItem.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/data/StorageService.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunSub.jar`: `t/me/bruhstudio/bruhfundesign/data/UserData.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/api/BMenuApi.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunmenu/api/InventorySession.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTalismans.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfuncharges/api/ChargesApi.class` лежит в `BruhFunCharges.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunTops.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunclan/ClansPlugin.class` лежит в `BruhFunClan.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfundmarket/service/ExchangeService.class` лежит в `BruhFunDMarket.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/compat/PersistentKeys.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/config/VisualValues.class` лежит в `BruhFunDungeon.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlFiles.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/storage/SqlYamlConfiguration.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunevents/util/Failures.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/BruhFunLoots.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/config/LootFiles.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunloots/roll/LootRoll.class` лежит в `BruhFunLoots.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/animation/Animator.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/command/ExecuteContext.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuCodecRegistry.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/menu/MenuMatrix.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/migration/commands/LegacyMenuCommands.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotBuildReason.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotContent.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunmenu/slot/SlotFactory.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/BruhFunSettingsApi.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/GameplayPreferences$Flag.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/GameplayPreferences.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/api/ValueScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/storage/SqlYamlConfiguration.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/ColorUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/TextUtil.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunUtils.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/action/Actions.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/api/Modules.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/api/StructureAccess.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/CommandRoot.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/helper/CommandDeps.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive$Category.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/command/list/admin/SubGive.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/Configs.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/ConfigException.class` лежит в `BruhFunEvents.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Keys.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/RequiredNode.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/helper/Values.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Messages.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/list/Settings.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/config/managed/SettingsDocuments.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/Effects.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/helper/EffectRegistry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/effect/list/Effect.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/AntiRelog.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/ArenaRestoreHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunClan.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunDungeonHook$Decision.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunDungeonHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/BruhFunRegionsHook.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/Orebfuscator.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/hook/list/WorldGuard.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractItemHandler.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/handler/InteractUse.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemMessages.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemTags.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/ItemYaml.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/libs/configurate/ConfigurationNode.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/AddTarget.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/ItemEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/PotionEffectEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/model/list/SoundEntry.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/Particles.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/particle/helper/ParticleEntryParser.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/cooldown/CooldownService$Type.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/cooldown/CooldownService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/gameplay/Gameplay.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/skin/SkinService.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/service/sound/Sounds.class` лежит в `BruhFunBuyer.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin$ItemCooldownEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin$SummonEntry.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/skin/list/Skin.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/BlockKey.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/Failures.class` лежит в `AntiRelog.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/LocationUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/MaterialUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/PlayerUtil.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunitems/util/ResourceUtil.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/api/SettingsScope.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWeapons.jar`: `t/me/bruhstudio/bruhfunsettings/util/TimeUtil.class` лежит в `BruhFunAuction.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/BoostedConfiguration.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/api/ConfigApi.class` лежит в `BruhFunEnchantments.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinTops.jar`: `t/me/bruhstudio/bruhfunsettings/config/bridge/PluginConfig.class` лежит в `BruhFunSettings.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncase/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuncase/crate/stat/OpenStore.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/ConfigRegistry.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/list/LootboxConfig.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/config/model/Lootbox.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/data/StorageService.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/data/UserData.class` лежит в `BruhFunDesign.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/item/ItemFactory.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfundesign/lootbox/key/KeyItem.class` лежит в `BruhFunCase.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/boot/Services.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/Items.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunitems/item/helper/CustomItem.class` лежит в `BruhFunItems.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/BruhFunMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuConfig.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/loader/MenuLoader.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/menu/AbstractMenu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmenu/menu/Menu.class` лежит в `BMenu.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/boot/Bootstrap.class` лежит в `BLibV2.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/item/Factory.class` лежит в `BruhFunModificators.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/model/Definition.class` лежит в `AuraSkills.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunmodificators/modifier/registry/ModifierRegistry.class` лежит в `BruhFunModificators.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/Main.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/database/list/ProfileUser.class` лежит в `BruhFunProfile.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/service/UserService$Gate.class` лежит в `BruhFunProfile.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunprofile/service/UserService.class` лежит в `BruhFunBattlepass.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfuntalismans/api/BruhFunTalismansAPI.class` лежит в `BruhFunTalismans.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/ForkModule.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/ModuleRegistry.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
- `BruhFunWinter.jar`: `t/me/bruhstudio/bruhfunutils/module/bottleexp/BottleExpModule.class` лежит в `BruhFunUtils.jar` под другим пакетом — перенос не делаю (ломает загрузку плагинов)
