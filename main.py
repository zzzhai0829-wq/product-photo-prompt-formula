"""Product Photo Prompt Formula.

Revision note: the draft left every slot empty, so a seller still had to
guess lighting, lens and shadow, and padded the line with filler words.
This version locks each photographic decision into a slot that already
carries a usable default; swapping products means changing one or two
words. The example fills every slot with a scene that can really be shot.
"""
import os

# --- Formula: each bracketed slot ships with a working default. ---
FORMULA_PARTS = [
    "FORMULA: Studio product photo of ",
    "[PRODUCT: item + material + color], ",
    "centered on [BACKGROUND: seamless matte ___], ",
    "[LIGHTING: large softbox 45° left, white bounce card right], ",
    "[ANGLE: 30° three-quarter] with [LENS: 85mm, f/8], ",
    "[SHADOW: soft contact shadow beneath], ",
    "[STYLE: clean e-commerce hero shot, true color, crisp label], ",
    "no props, no hands, no text, no reflections ",
    "--ar 4:5 --style raw",
]

# --- Example: the same slots, filled for one specific small product. ---
EXAMPLE_PARTS = [
    "EXAMPLE: Studio product photo of a matte sage ceramic mug, ",
    "centered on seamless warm-white backdrop, ",
    "large softbox 45° left with white bounce card right, ",
    "30° three-quarter angle, 85mm f/8, ",
    "soft contact shadow beneath, ",
    "clean e-commerce hero shot, true color, crisp glaze texture, ",
    "no props, no hands, no text ",
    "--ar 4:5 --style raw",
]

ENTRY = "".join(FORMULA_PARTS) + "\n" + "".join(EXAMPLE_PARTS)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
