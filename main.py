#!/usr/bin/env python3
"""Milo Animation Formula - scene-locked prompt/workflow formula.

Writes the complete formula to /output/entry.txt (gate: 1-1000 UTF-8 chars).
The formula is assembled from locked blocks so every scene reuses the
exact same character, sound and look definitions - nothing drifts.
"""

import os

LOCK = (
    "Milo, orange tabby kitten, cream belly, white chest patch, green eyes, "
    "pink nose, brass bell collar; big head, 1:2 head:body; soft 3D fur, "
    "warm rim light."
)

LOOK = (
    "rainy teal-blue night; lantern amber = only warm light; 16:9, 24fps, "
    "seed 7, CFG 7, motion 4/10."
)

SOUND = (
    "rain loop -18dB + lantern hum 220Hz -24dB + music-box C major, 60bpm; "
    "no dialogue; purr/meow only."
)

WORKFLOW = (
    "1 lock-sheet still 2 Kling 2.1 image-to-video, 5s, locked camera "
    "3 next scene starts from prev last frame 4 Topaz 2x upscale "
    "5 LUT LanternWarm 6 DaVinci mix, -16 LUFS. "
    "Check each cut: eyes, bell, patch."
)

SCENES = [
    "1 Rain street - Milo under awning, wide.",
    "2 First drops - close-up, ears twitch.",
    "3 Alley - follows glow, tracking.",
    "4 Lantern found - low angle, light flares.",
    "5 Paw touches - macro, hum swells.",
    "6 Glow spreads - Milo lit amber, slow push-in.",
    "7 Home - lantern by window, rain fades, music box resolves.",
]

def build_formula() -> str:
    lines = [
        "MILO ANIMATION FORMULA (scene-locked).",
        "LOCK (verbatim in every prompt): " + LOCK,
        "LOOK: " + LOOK,
        "SOUND (every scene): " + SOUND,
        "WORKFLOW: " + WORKFLOW,
    ]
    lines.append("SCENES (LOCK + line + camera): " + " ".join(SCENES))
    return "\n".join(lines)


def main() -> None:
    text = build_formula()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
