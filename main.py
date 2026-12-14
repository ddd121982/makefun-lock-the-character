"""Entry for Lock the Character, Lock the Look.

Choice: identity is locked with checkable anchors (exact palette hexes,
proportions, outfit pieces) rather than adjectives, and every later step
reuses the same reference sheet, seed and voice profile, so drift has a
specific fix in the troubleshooting line instead of a re-roll.
"""

import os

ENTRY = """1 LOCK: Reference sheet: front/side/back/3 expressions; anchors never change: round face, amber eyes, black bob+red clip, teal hoodie, cream trousers, red sneakers, 4-head proportions, palette #0F766E/#FFF7E6/#DC2626. 2 SHOT: '[Mika, same face/hair/outfit], [action], [camera: locked 35mm, eye-level], [light: soft window left], [style: flat 2D, thick outline], negative: extra fingers, morphing, text.' 3 CONTINUITY: reuse seed+reference image every shot; same wardrobe/props/background; match cut on action; check clip side/shoe color pre-render. 4 SOUND: one voice profile (girl, 10, bright, medium pace); record dialogue first, 0.3s pauses, lip-sync to waveform, room tone -30dB, music -18dB under voice, SFX only on visible actions. 5 QC: fix flicker/warped hands, upscale 1080x1920, interpolate 24fps, denoise, export H.264 CRF18, AAC 48kHz. TROUBLE: face drifts→stronger reference/lower motion; outfit changes→repeat anchors; voice shifts→reuse profile; noisy→lower music, re-record close."""

# Gate: 1-1000 characters.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main() -> None:
    # Prefer the platform output dir; fall back to a local one.
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
