#!/usr/bin/env python3
"""
mood_light.palette
~~~~~~~~~~~~~~~~~~
Generates beautiful, deterministic color palettes from mood names.
Uses curated base palettes with optional seeded randomization for variety.
"""

import hashlib
import random
from typing import NamedTuple


class Color(NamedTuple):
    """An RGB color with convenience accessors."""
    r: int
    g: int
    b: int

    @property
    def hex(self) -> str:
        return f"#{self.r:02X}{self.g:02X}{self.b:02X}"

    @property
    def rgb(self) -> str:
        return f"rgb({self.r}, {self.g}, {self.b})"

    @property
    def ansi_fg(self) -> str:
        """ANSI escape code for 24-bit foreground color."""
        return f"\033[38;2;{self.r};{self.g};{self.b}m"

    @property
    def ansi_bg(self) -> str:
        """ANSI escape code for 24-bit background color."""
        return f"\034[38;2;{self.r};{self.g};{self.b}m"

    @property
    def luminance(self) -> float:
        """Relative luminance (0-1) per WCAG."""
        def linearize(v: float) -> float:
            v = v / 255.0
            return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
        return 0.2126 * linearize(self.r) + 0.7152 * linearize(self.g) + 0.0722 * linearize(self.b)

    @property
    def contrast_text(self) -> str:
        """Returns ANSI code for black or white text depending on luminance."""
        return "\033[38;2;255;255;255m" if self.luminance < 0.4 else "\033[38;2;0;0;0m"

    def shift(self, amount: int = 20) -> "Color":
        """Shift all channels by ±amount, clamped to 0-255."""
        return Color(
            max(0, min(255, self.r + amount)),
            max(0, min(255, self.g + amount)),
            max(0, min(255, self.b + amount)),
        )

    def blend(self, other: "Color", ratio: float = 0.5) -> "Color":
        """Blend with another color at the given ratio (0=self, 1=other)."""
        return Color(
            int(self.r * (1 - ratio) + other.r * ratio),
            int(self.g * (1 - ratio) + other.g * ratio),
            int(self.b * (1 - ratio) + other.b * ratio),
        )


class Palette(NamedTuple):
    name: str
    mood: str
    colors: list[Color]

    @property
    def primary(self) -> Color:
        return self.colors[0]

    @property
    def secondary(self) -> Color:
        if len(self.colors) > 1:
            return self.colors[1]
        return self.colors[0]

    @property
    def background(self) -> Color:
        return self.colors[-1]

    @property
    def accent(self) -> Color:
        mid = len(self.colors) // 2
        return self.colors[mid]


# Curated base palettes per canonical mood family
BASE_PALETTES: dict[str, list[Color]] = {
    "happy": [
        Color(255, 214, 0),   # Sunshine Yellow
        Color(255, 167, 38),  # Orange Zest
        Color(255, 107, 107), # Coral Pink
        Color(171, 71, 188),  # Playful Purple
        Color(66, 165, 245),  # Sky Blue
    ],
    "sad": [
        Color(120, 144, 156), # Blue Grey
        Color(100, 116, 139), # Slate
        Color(96, 125, 139),  # Cool Blue Grey
        Color(144, 164, 174), # Light Blue Grey
        Color(69, 90, 100),   # Deep Blue Grey
    ],
    "calm": [
        Color(129, 199, 132), # Soft Green
        Color(165, 214, 167), # Mint
        Color(176, 190, 197), # Light Grey Blue
        Color(206, 212, 218), # Pale Grey
        Color(100, 181, 246), # Light Blue
    ],
    "energetic": [
        Color(255, 61, 0),    # Electric Red
        Color(255, 171, 0),   # Lightning Yellow
        Color(0, 200, 83),    # Neon Green
        Color(33, 150, 243),  # Electric Blue
        Color(171, 71, 188),  # Vivid Purple
    ],
    "romantic": [
        Color(239, 83, 80),   # Rose
        Color(255, 112, 67),  # Peach
        Color(216, 191, 216), # Thistle
        Color(255, 171, 145), # Salmon Pink
        Color(186, 104, 200), # Soft Lavender
    ],
    "mysterious": [
        Color(48, 63, 84),    # Deep Navy
        Color(74, 35, 90),    # Dark Purple
        Color(106, 27, 154),  # Royal Purple
        Color(38, 50, 56),    # Charcoal
        Color(0, 77, 64),     # Deep Teal
    ],
    "creative": [
        Color(255, 64, 129),  # Neon Pink
        Color(0, 176, 255),   # Cyan
        Color(255, 214, 0),   # Gold
        Color(102, 187, 106), # Lime Green
        Color(124, 77, 255),  # Electric Violet
    ],
    "angry": [
        Color(198, 40, 40),   # Dark Red
        Color(255, 87, 34),   # Burnt Orange
        Color(255, 193, 7),   # Warning Amber
        Color(139, 0, 0),     # Deep Crimson
        Color(229, 57, 53),   # Bright Red
    ],
    "hopeful": [
        Color(76, 175, 80),   # Fresh Green
        Color(139, 195, 74),  # Light Green
        Color(255, 238, 88),  # Sunny Yellow
        Color(0, 150, 136),   # Teal
        Color(100, 181, 246), # Hope Blue
    ],
    "cozy": [
        Color(161, 136, 127), # Warm Taupe
        Color(207, 172, 146), # Beige
        Color(215, 204, 200), # Warm Grey
        Color(255, 138, 101), # Terra Cotta
        Color(141, 110, 99),  # Coffee Brown
    ],
    "focused": [
        Color(33, 150, 243),  # Clear Blue
        Color(0, 150, 136),   # Focused Teal
        Color(63, 81, 181),   # Indigo
        Color(255, 160, 0),   # Amber Accent
        Color(96, 125, 139),  # Slate
    ],
    "playful": [
        Color(255, 87, 34),   # Tangerine
        Color(76, 175, 80),   # Grass Green
        Color(156, 39, 176),  # Bubblegum Purple
        Color(255, 235, 59),  # Lemon Yellow
        Color(3, 169, 244),   # Pool Blue
    ],
    "anxious": [
        Color(255, 235, 59),  # Pale Yellow
        Color(255, 255, 255), # White
        Color(158, 158, 158), # Grey
        Color(255, 255, 0),   # Bright Yellow
        Color(255, 193, 7),   # Amber
    ],
    "confident": [
        Color(13, 71, 161),   # Deep Blue
        Color(255, 193, 7),   # Gold
        Color(21, 101, 192),  # Royal Blue
        Color(255, 215, 0),   # Bright Gold
        Color(0, 0, 0),       # Black
    ],
}

RESET = "\033[0m"
BLOCK = "████"


def generate_palette(mood: str, variety_seed: str | None = None) -> Palette:
    """
    Generate a color palette for the given mood.
    
    Args:
        mood: A canonical mood name (e.g. "happy", "calm")
        variety_seed: Optional string to produce a variation of the base palette.
                      Same seed = same palette. Different seed = different palette.
    """
    base_colors = list(BASE_PALETTES.get(mood, BASE_PALETTES["happy"]))

    if variety_seed:
        # Use seed to create deterministic variation
        seed_hash = int(hashlib.md5(variety_seed.encode()).hexdigest()[:8], 16)
        rng = random.Random(seed_hash)
        
        varied = []
        for color in base_colors:
            shift = rng.randint(-25, 25)
            varied.append(Color(
                max(0, min(255, color.r + shift)),
                max(0, min(255, color.g + shift)),
                max(0, min(255, color.b + shift)),
            ))
        base_colors = varied

    return Palette(name=f"{mood}", mood=mood, colors=base_colors)


def render_terminal_palette(palette: Palette, compact: bool = False) -> str:
    """Render a palette as a colored terminal string."""
    lines = []
    lines.append(f"\n  {palette.name.upper()} palette\n")

    if compact:
        # Single line of color blocks
        blocks = "".join(f"\033[38;2;{c.r};{c.g};{c.b}m{RESET}██" for c in palette.colors)
        lines.append(f"  {blocks}{RESET}\n")
    else:
        for i, color in enumerate(palette.colors):
            label = ["primary", "secondary", "accent", "support", "base"][min(i, 4)]
            # Show color block + hex + rgb with colored background
            lines.append(
                f"  \033[48;2;{color.r};{color.g};{color.b}m  {RESET} "
                f"{label:>8s}  {color.hex}  {color.rgb}\n"
            )

    lines.append(f"\n  {len(palette.colors)} colors\n")
    lines.append(RESET)
    return "".join(lines)


def render_css_variables(palette: Palette) -> str:
    """Render palette as CSS custom properties."""
    lines = [":root {"]
    labels = ["primary", "secondary", "accent", "support", "base"]
    for i, color in enumerate(palette.colors):
        label = f"--color-{labels[min(i, 4)]}"
        lines.append(f"  {label}: {color.hex};")
    lines.append("}")
    return "\n".join(lines)


def render_json_palette(palette: Palette) -> str:
    """Render palette as JSON."""
    import json
    data = {
        "name": palette.name,
        "mood": palette.mood,
        "colors": [
            {"hex": c.hex, "rgb": f"({c.r}, {c.g}, {c.b})"}
            for c in palette.colors
        ],
    }
    return json.dumps(data, indent=2)


def render_scss_variables(palette: Palette) -> str:
    """Render palette as SCSS variables."""
    lines = [f"// Mood: {palette.mood}"]
    labels = ["primary", "secondary", "accent", "support", "base"]
    for i, color in enumerate(palette.colors):
        label = f"${labels[min(i, 4)]}"
        lines.append(f"{label}: {color.hex};")
    return "\n".join(lines)
