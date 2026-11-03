# Blocky 2.5 Font

A compact 5-line FIGlet font **Blocky 2.5**, created for the game *Dungeon Revizor: The Game*.

## AI WAS USED FOR AUTOMATIZATION
I WAS TOO LAZY TO MANUALLY ADD BRAZILIAN TO THE FILE, BECAUSE I DON`T EVEN KNEW HOW IT LOOKED BEFORE IT GENERATED PLACE WHERE TO DRAW FOR ME. 

## Features

- **5 lines height** — ideal for terminal interfaces with limited space.
- **Full language support**:
  - Basic Latin.
  - Cyrillic (Ukrainian: А-Я, Ґ, Є, І, Ї; Belarusian: Ў, Ё, Ы, Э, І).
  - Latin Extended (Polish: Ą, Ć, Ę, Ł, Ń, Ó, Ś, Ź, Ż).
  - Latin Extended (Brazilian Portuguese: Á, À, Â, Ã, Ç, É, Ê, Í, Ó, Ô, Õ, Ú).
- **Specific kerning**: 1 space between letters, 2 spaces for the space character.

## Examples

### English
<img src="examples/example_eng.png" alt="English Example" width="720">

### Ukrainian
<img src="examples/example_ukr.png" alt="Ukrainian Example" width="720">

### Belarusian
<img src="examples/example_bel.png" alt="Belarusian Example" width="720">

### Polish
<img src="examples/example_pol.png" alt="Polish Example" width="720">

## Files

- `blocky_25.flf` — font file in FIGlet format.
- `install.py` — script to install into the system `pyfiglet` directory.
- `demo.py` — quick demonstration of the font.

## Installation

```bash
pip install pyfiglet
python install.py
```

Test:
```bash
pyfiglet -f blocky_25 "Hello"
```

## Use in code

```python
import pyfiglet

# Temporary .flf file connection
pyfiglet.FigletFont.installFonts("blocky_25.flf")
print(pyfiglet.Figlet(font="blocky_25").renderText("Hello"))
```

## License

This font is distributed under the **MIT** license (see [LICENSE](LICENSE)).
Author: Pan Vena (Lazy AIs), 2026.

---

## 🎮 Check out Dungeon Revizor: The Game!

This font was originally created to be used in **Dungeon Revizor: The Game**. If you enjoy our open-source tools and assets, please consider supporting our team by adding the game to your Steam Wishlist! Your support helps us create more awesome stuff!
