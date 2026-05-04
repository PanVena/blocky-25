# Blocky 2.5 Font

Компактний 5-рядковий FIGlet-шрифт **Blocky 2.5**, створений для гри *Dungeon Revizor: The Game*.

> A compact 5-line FIGlet font **Blocky 2.5**, created for the game *Dungeon Revizor: The Game*.

## Особливості / Features

- **Висота 5 рядків** — ідеально для термінальних інтерфейсів з обмеженим простором.
- **Повна підтримка мов**:
  - Латиниця (Basic Latin).
  - Українська (Cyrillic: А-Я, Ґ, Є, І, Ї).
  - Польська (Latin Extended: Ą, Ć, Ę, Ł, Ń, Ó, Ś, Ź, Ż).
- **Специфічний кернінг**: 1 пробіл між літерами, 2 пробіли для символу пробілу.

## Файли / Files

- `blocky_25.flf` — файл шрифту у форматі FIGlet.
- `install.py` — скрипт для встановлення у системну директорію `pyfiglet`.
- `demo.py` — швидка демонстрація роботи шрифту.

## Встановлення / Installation

```bash
pip install pyfiglet
python install.py
```

Перевірка:
```bash
pyfiglet -f blocky_25 "Привіт"
```

## Використання у коді / Use in code

```python
import pyfiglet

# Тимчасове підключення .flf файлу
pyfiglet.FigletFont.installFonts("blocky_25.flf")
print(pyfiglet.Figlet(font="blocky_25").renderText("Hello"))
```

## Ліцензія / License

Цей шрифт поширюється за ліцензією **MIT** (див. [LICENSE](LICENSE)).
Автор: Pan Vena (Ліниві ШІ / Lazy AIs), 2026.
