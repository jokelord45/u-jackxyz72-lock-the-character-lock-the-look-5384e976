#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one reusable AI video formula (character lock, sound, finish) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: 1-1000 UTF-8 characters. Stdlib only, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "LOCK: Build a reference sheet (front/side/back, expressions, outfit, palette, "
    "proportions, signature prop); paste its ID + seed/LoRA/reference image into every shot; never "
    "redesign face, hair, wardrobe, props or background.\n"
    "SHOT TEMPLATE: [CHARACTER ID + anchors], [action/expression], [scene], "
    "[camera/lens], [lighting], [style/palette]; continuity: same seed, outfit, "
    "props, screen direction; match-cut on movement. NEGATIVE: new face, extra "
    "fingers, wardrobe/color drift, morphing, flicker, text.\n"
    "SOUND: one voice profile (age, accent, pace, pitch); record/generate all lines "
    "in one pass, lip-sync to phonemes, dialogue first, then room ambience, music "
    "ducked under speech, SFX only on visible action, timed to the frame.\n"
    "FINISH: fix drift/flicker frame-by-frame, upscale 2x, interpolate to 24/30fps, "
    "grade once, export H.264, sRGB, loudness -14 LUFS. CHECK: pause each cut—same "
    "character? same voice? clean edges? If not, regenerate that shot, never patch "
    "the story around it."
)

MAX_CHARS = 1000


def validate(text: str) -> None:
    if not text.strip():
        raise SystemExit("entry invalid: empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry invalid: {len(text)} characters > {MAX_CHARS}")
    for required in ("reference sheet", "seed/LoRA", "NEGATIVE:", "lip-sync",
                     "upscale", "interpolate", "CHECK:"):
        if required not in text:
            raise SystemExit(f"entry invalid: missing {required!r}")


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
