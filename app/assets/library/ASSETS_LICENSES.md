# Манифест лицензий встроенных ресурсов (раздел 6.4 ТЗ)

## Шрифты

| Файл | Автор | Лицензия | Источник | Дата добавления |
|------|-------|----------|----------|-----------------|
| PT Serif (Regular, Bold, Italic, Bold Italic) | PT Fonts / Paratype | SIL OFL 1.1 | https://fonts.google.com/specimen/PT+Serif | 2026-12-16 |
| PT Sans (Regular, Bold, Italic, Bold Italic) | PT Fonts / Paratype | SIL OFL 1.1 | https://fonts.google.com/specimen/PT+Sans | 2026-12-16 |

## Системные библиотеки (распространяются с бандлом PyInstaller)

| Библиотека | Версия | Лицензия | Источник | Назначение |
|------------|--------|----------|----------|------------|
| cairo | из набора GTK для Windows (tschoonj) | LGPL 2.1+ | https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer | Рендер SVG → PNG/PDF через cairosvg/cairocffi |
| freetype | из набора GTK для Windows (tschoonj) | FTL (FreeType License) | https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer | Рasterизация шрифтов для cairo |

Примечание: динамическое связывание LGPL- и FTL-библиотек допустимо по их лицензиям.