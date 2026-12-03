# Текущее состояние работы

- 3 декабря опубликован [v0.8.0](https://github.com/Ivan-Shivarshinov/bl-exhibit-manager/releases/tag/v0.8.0), отмечен Latest. Тег указывает на проверенную ревизию приложения `774c211` из ветки `codex/material-intake-search`. Все четыре публичные загрузки проверены без авторизации, размеры и SHA-256 совпали. [Сценарии и результаты](MATERIAL-INTAKE-VALIDATION.md).
- Все три ZIP из CI 47057757831 проверены нативно, включая обновление, откат и обмен архивами между Windows x64, Mac Intel и Apple Silicon. Пакеты с проверенными суммами в `release/0.8.0/`, локальные отчёты и прежние пакеты в `output/qa-v080/ocr-fixes/`. [Сборка](https://github.com/Ivan-Shivarshinov/bl-exhibit-manager/actions/runs/47057757831).
- Действующие файлы Word в `output/manual-v040-acceptance-20261005/data/` сохранять при уборке проверочных сборок. Записи предыдущей очистки в `output/cleanup-20261031/`. Частные материалы сканирования хранятся в codex-security storage вне Git.
