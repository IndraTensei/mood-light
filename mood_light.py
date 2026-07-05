#!/usr/bin/env python3
"""
mood-light — A mood ring for your terminal. 🎨

Type how you feel, get a beautiful color palette.
"""

import argparse
import sys

from mood_synonyms import resolve_mood, list_moods, get_synonyms
from palette import (
    generate_palette,
    render_terminal_palette,
    render_css_variables,
    render_json_palette,
    render_scss_variables,
    RESET,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mood-light",
        description="🎨 Generate a color palette from your mood.",
        epilog="Example: mood-light happy --format css",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "mood",
        nargs="?",
        default=None,
        help="How you're feeling (e.g. happy, calm, mysterious)",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available mood families",
    )
    parser.add_argument(
        "--format", "-f",
        choices=["terminal", "css", "json", "scss"],
        default="terminal",
        help="Output format (default: terminal)",
    )
    parser.add_argument(
        "--seed", "-s",
        default=None,
        help="Variety seed — same seed = same palette variation",
    )
    parser.add_argument(
        "--compact", "-c",
        action="store_true",
        help="Compact terminal output (single line)",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Show all mood palettes at once",
    )
    parser.add_argument(
        "--random",
        action="store_true",
        help="Generate a random mood palette",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    # --list: show available moods
    if args.list:
        print("\n  Available mood families:\n")
        for mood in list_moods():
            syns = get_synonyms(mood)
            sample = ", ".join(syns[:5])
            print(f"    {mood:12s} — {sample}...")
        print(f"\n    {len(list_moods())} moods total. Any synonym works!\n")
        return 0

    # --all: show all palettes
    if args.all:
        for mood in list_moods():
            palette = generate_palette(mood, variety_seed=args.seed)
            output = _render(palette, args.format, args.compact)
            print(output)
        return 0

    # --random: generate a random mood palette
    if args.random:
        import random
        moods = list_moods()
        random_mood = random.choice(moods)
        palette = generate_palette(random_mood, variety_seed=args.seed)
        output = _render(palette, args.format, args.compact)
        print(f"  Random mood: {random_mood}\n")
        print(output)
        return 0

    # Need a mood
    if args.mood is None:
        parser.print_help()
        print("\n  Tip: Use --list to see all available moods.\n")
        return 1

    # Resolve mood and generate palette
    canonical = resolve_mood(args.mood)
    if canonical != args.mood.lower().strip():
        print(f"  ✨ '{args.mood}' → {canonical}\n")

    palette = generate_palette(canonical, variety_seed=args.seed)
    output = _render(palette, args.format, args.compact)
    print(output)
    return 0


def _render(palette, fmt: str, compact: bool) -> str:
    if fmt == "css":
        return render_css_variables(palette)
    elif fmt == "json":
        return render_json_palette(palette)
    elif fmt == "scss":
        return render_scss_variables(palette)
    else:
        return render_terminal_palette(palette, compact=compact)


if __name__ == "__main__":
    sys.exit(main())
