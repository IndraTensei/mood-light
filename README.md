# mood-light

> A mood ring for your terminal — type how you feel, get a beautiful color palette.

`mood-light` is a delightful CLI tool that transforms your emotions into curated color palettes. Whether you're feeling **melancholy**, **energetic**, or **mysterious**, mood-light generates a 5-color palette you can use in your designs, projects, or just to brighten your day.

No API keys. No dependencies. Just pure terminal magic.

---

## Features

- **14 mood families** — happy, sad, calm, energetic, romantic, mysterious, creative, angry, hopeful, cozy, focused, playful, anxious, confident
- **Fuzzy mood matching** — type "blissful" and it knows you mean "happy"
- **Multiple output formats** — terminal preview, CSS variables, SCSS variables, JSON
- **Variety seeds** — generate different variations of the same mood palette
- **Random mode** — get a surprise palette with --random flag
- **Zero dependencies** — pure Python 3.10+, no pip install needed
- **Beautiful terminal output** — full 24-bit color previews right in your shell

---

## Installation

```bash
# Clone the repo
git clone https://github.com/IndraTensei/mood-light.git
cd mood-light

# Make it executable
chmod +x mood_light.py

# Optional: add to your PATH
ln -s "$(pwd)/mood_light.py" ~/.local/bin/mood-light
```

**Requirements:** Python 3.10+ (uses `match` syntax and `|` union types)

---

## Usage

### Basic — just type how you feel

```bash
./mood_light.py happy
```

### List all available moods

```bash
./mood_light.py --list
```

### Export as CSS variables

```bash
./mood_light.py calm --format css
```

Output:
```css
:root {
  --color-primary: #81C784;
  --color-secondary: #A5D6A7;
  --color-accent: #B0BEC5;
  --color-support: #CED6DA;
  --color-base: #64B5F6;
}
```

### Export as JSON

```bash
./mood_light.py mysterious --format json
```

Output:
```json
{
  "name": "mysterious",
  "mood": "mysterious",
  "colors": [
    {"hex": "#303F54", "rgb": "(48, 63, 84)"},
    {"hex": "#4A235A", "rgb": "(74, 35, 90)"},
    {"hex": "#6A1B9A", "rgb": "(106, 27, 154)"},
    {"hex": "#263238", "rgb": "(38, 50, 56)"},
    {"hex": "#004D40", "rgb": "(0, 77, 64)"}
  ]
}
```

### Generate a variation with a seed

```bash
./mood_light.py cozy --seed autumn
./mood_light.py cozy --seed winter
```

Same mood, different palettes — the seed shifts colors deterministically.

### Random palette

```bash
./mood_light.py --random
```

Get a surprise palette from a randomly selected mood.

### Show all palettes at once

```bash
./mood_light.py --all
```

### Compact mode

```bash
./mood_light.py energetic --compact
```

---

## Mood Families

| Mood | Example Triggers | Vibe |
|------|-----------------|------|
| `happy` | joyful, glad, ecstatic, grateful | Sunshine & warmth |
| `sad` | melancholy, blue, nostalgic, lonely | Cool blue-greys |
| `calm` | peaceful, zen, serene, mindful | Soft greens & blues |
| `energetic` | pumped, hyped, motivated, intense | Electric & vivid |
| `romantic` | loving, tender, dreamy, flirty | Rose & lavender |
| `mysterious` | dark, ethereal, arcane, surreal | Deep purples & navy |
| `creative` | inspired, imaginative, artistic | Neon & bold |
| `angry` | furious, frustrated, rage | Red & fire |
| `hopeful` | optimistic, positive, confident | Fresh greens & teal |
| `cozy` | warm, snug, hygge, comfortable | Earth tones & taupe |
| `focused` | determined, sharp, disciplined | Clear blues & indigo |
| `playful` | fun, silly, goofy, whimsical | Bright & bubbly |
| `anxious` | worried, nervous, tense, uneasy | Muted yellows & greys |
| `confident` | assured, bold, self-assured, empowered | Strong blues & golds |

Any synonym works — the fuzzy matcher handles typos and variations automatically!

---

## How It Works

1. **Mood Resolution** — Your input word is matched against 100+ emotion synonyms using fuzzy string matching
2. **Palette Selection** — The matched mood family selects a curated 5-color palette
3. **Optional Variation** — A seed value (if provided) deterministically shifts the colors for variety
4. **Output** — Rendered in your chosen format (terminal, CSS, SCSS, or JSON)

---

## Contributing

Contributions are welcome! Here are some ideas:

- Add more mood families
- Add more output formats (Tailwind config, Adobe Swase, GIMP palette)
- Add a `--blend` flag to mix two moods together
- Add wallpaper/image generation from palettes

```bash
# Fork and clone
git clone https://github.com/IndraTensei/mood-light.git
cd mood-light

# Make your changes, then test
python3 mood_light.py happy
python3 mood_light.py --list

# Submit a PR!
```

---

## License

MIT License — use it, modify it, share it. Make something beautiful.
