# Манифест лицензий встроенных ресурсов (раздел 6.4 ТЗ)

## Шрифты

| Файл | Автор | Лицензия | Источник | Дата добавления |
|------|-------|----------|----------|-----------------|
| PT Serif (Regular, Bold, Italic, Bold Italic) | PT Fonts / Paratype | SIL OFL 1.1 | https://fonts.google.com/specimen/PT+Serif | 2026-12-16 |
| PT Sans (Regular, Bold, Italic, Bold Italic) | PT Fonts / Paratype | SIL OFL 1.1 | https://fonts.google.com/specimen/PT+Sans | 2026-12-16 |

## Системные библиотеки (распространяются с бандлом PyInstaller)

Источник всех DLL: GTK3 Runtime для Windows, версия 3.24.31-2022-01-04 (tschoonj),
установщик: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases/download/2022-01-04/gtk3-runtime-3.24.31-2022-01-04-ts-win64.exe
Путь установки: `G:\Program Files\GTK3-Runtime Win64\bin\`

| Библиотека | Файл DLL | Версия | Лицензия | Назначение |
|------------|----------|--------|----------|------------|
| cairo | libcairo-2.dll | из GTK 3.24.31 (tschoonj) | LGPL 2.1+ | Рендер SVG → PNG/PDF через cairosvg/cairocffi |
| pixman | libpixman-1-0.dll | из GTK 3.24.31 (tschoonj) | LGPL 2.1+ | Манипуляция пикселями для cairo |
| freetype | libfreetype-6.dll | 2.11.1 | FTL (FreeType License) | Растеризация шрифтов для cairo |
| fontconfig | libfontconfig-1.dll | из GTK 3.24.31 (tschoonj) | MIT/X | Настройка шрифтов |
| libpng | libpng16-16.dll | из GTK 3.24.31 (tschoonj) | libpng license | Декодирование PNG |
| zlib | zlib1.dll | из GTK 3.24.31 (tschoonj) | zlib license | Сжатие данных |
| expat | libexpat-1.dll | из GTK 3.24.31 (tschoonj) | MIT | Парсинг XML |
| bzip2 | libbz2-1.dll | из GTK 3.24.31 (tschoonj) | bzip2 license | Сжатие данных |
| glib | libglib-2.0-0.dll | из GTK 3.24.31 (tschoonj) | LGPL 2.1+ | Утилиты системы типов |
| iconv | libiconv-2.dll | из GTK 3.24.31 (tschoonj) | LGPL | Преобразование кодировок |
| winpthread | libwinpthread-1.dll | из GTK 3.24.31 (tschoonj) | MIT | Потоки Windows |

Примечание: динамическое связывание LGPL- и FTL-библиотек допустимо по их лицензиям.
Pango и gdk-pixbuf не требуются cairosvg (подтверждено заказчиком).