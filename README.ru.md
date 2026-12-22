# Atmospheric Websites

Навык для Claude от студии [TorosMediaWorks](https://torosmediaworks.com). Помогает делать сайты, у которых есть собственная атмосфера, и доводить их от замысла до запуска.

[English](README.md)

## Что внутри

- Семь этапов работы: замысел, макет, основа, код, проверка, запуск, жизнь после запуска.
- Справочники по дизайну, удобству, безопасности, поисковикам и типичным ошибкам.
- `check_site.py` — проверка вёрстки на 12 ширинах экрана и основы для поисковиков.
- `pack_update.py` — архив обновления без настроек; останавливается, если находит живой ключ.

## Установка

**Claude в браузере или приложении.** Скачайте [atmospheric-websites-ru.skill](https://github.com/torosovm-arch/atmospheric-websites/raw/main/downloads/atmospheric-websites-ru.skill). Откройте https://claude.ai/plugins → Add → Upload plugin и выберите файл. Если он не принимается, переименуйте `.skill` в `.zip`. Выполнение кода должно быть включено.

**Claude Code.**
```
claude plugin marketplace add torosovm-arch/atmospheric-websites
claude plugin install atmospheric-websites-ru@torosmediaworks
```

## Как пользоваться

Напишите, например: «Сделай сайт для маленькой пекарни, чтобы пахло хлебом с первого экрана».

Скриптам нужен Python 3; для `check_site.py` ещё Playwright и Chrome или Chromium.

## Лицензия

MIT. Используйте, меняйте и делитесь, сохраняя указание авторства.
