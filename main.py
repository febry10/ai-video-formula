"""AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes one repeatable AI-animation formula (998 chars, no trailing newline)
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
Python 3 stdlib only; no network, no secrets, deterministic output.
"""

import os

FORMULA = (
    "FORMULA: LOCKED AI ANIMATION. "
    "1 CHAR SHEET: Milo=small orange tabby, big green eyes, blue knitted scarf; "
    "one sheet w/ front/side/close-up; seed 42; same ref img always. "
    "2 PROMPT TEMPLATE: [CHAR]+[ACTION]+[SETTING]+[LIGHT]+[STYLE]+[CAMERA]+[MOTION]. "
    "3 TOOLS: Midjourney v7 stills > Kling 2.1 img2vid, 9:16 1080x1920 24fps, "
    "5s/scene, Pixar-style 3D; ElevenLabs voice Milo=warm tenor, 1 voice each friend; "
    "CapCut edit; Suno piano score. "
    "4 SOUND: rain loop -18dB, piano 70BPM C-major, meow SFX same take; "
    "duck music -6dB under dialogue. "
    "5 MOTION: push-in 0.5x, no pan >15deg, motion brush only on Milo+lantern, "
    "cfg 0.6, denoise 0.35. "
    "6 WORKFLOW: sheet > seed stills > approve > video > voice > mix > QC frame-match. "
    "7 SCENES: S1 Milo walks in gentle rain, lantern unlit, grey-blue. "
    "S2 lantern glows warm gold, rain turns sparkles, close-up eyes. "
    "S3 Milo shares light w/ friends under big umbrella, wide shot. "
    "8 HANDOFF: last frame of scene N = first frame of N+1; "
    "re-check sheet+seed+voice each render."
)


REQUIRED_KEYWORDS = ("seed", "voice", "1080x1920")
MIN_FORMULA_LEN = 1
MAX_FORMULA_LEN = 1000


def validate(formula: str) -> str:
    """Validate a formula before it is written.

    Rules: non-empty and not blank, 1-1000 chars, and must contain the
    required lock keywords ("seed", "voice", "1080x1920") so the
    character, sound and quality locks are never silently dropped.
    Returns the formula unchanged when it passes; raises ValueError
    with a precise reason otherwise.
    """
    if not isinstance(formula, str) or not formula.strip():
        raise ValueError("formula must be a non-empty string")
    if not MIN_FORMULA_LEN <= len(formula) <= MAX_FORMULA_LEN:
        raise ValueError(
            f"formula must be {MIN_FORMULA_LEN}-{MAX_FORMULA_LEN} chars, "
            f"got {len(formula)}"
        )
    missing = [kw for kw in REQUIRED_KEYWORDS if kw not in formula]
    if missing:
        raise ValueError(f"formula missing required keywords: {', '.join(missing)}")
    return formula


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validate(FORMULA))


if __name__ == "__main__":
    main()
