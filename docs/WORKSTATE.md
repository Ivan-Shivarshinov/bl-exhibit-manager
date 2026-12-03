# Текущее состояние работы

- Кандидат 0.8.0 в `codex/material-intake-search` готов к публикации. Ревизия приложения `774c211` исправляет OCR сканов с номером страницы, смену языка черновика и перенос сверенного текста из библиотеки. [Сценарии и результаты](MATERIAL-INTAKE-VALIDATION.md).
- Все три ZIP из CI 47057757831 проверены нативно, включая обновление, откат и обмен архивами между Windows x64, Mac Intel и Apple Silicon. Пакеты с проверенными суммами в `release/0.8.0/`, локальные отчёты и прежние пакеты в `output/qa-v080/ocr-fixes/`. [Сборка](https://github.com/Ivan-Shivarshinov/bl-exhibit-manager/actions/runs/47057757831).
- Последний публичный выпуск — 0.7.0, тег `7a40ef9`. Его локальные пакеты в `release/0.7.0/`, материалы проверки в `output/qa-v070/`. [Публичный релиз](https://github.com/Ivan-Shivarshinov/bl-exhibit-manager/releases/tag/v0.7.0). [Проверка 0.7.0](PDF-VOLUMES-VALIDATION.md).
- Действующие файлы Word в `output/manual-v040-acceptance-20261005/data/` сохранять при уборке проверочных сборок. Записи предыдущей очистки в `output/cleanup-20261031/`. Частные материалы сканирования хранятся в codex-security storage вне Git.
