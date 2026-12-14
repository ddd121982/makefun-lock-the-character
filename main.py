"""Entry for Lock the Character, Lock the Look.

Choice: identity is locked with checkable anchors (exact palette hexes,
proportions, outfit pieces) rather than adjectives, and every later step
reuses the same reference sheet, seed and voice profile, so drift has a
specific fix in the troubleshooting line instead of a re-roll.
"""

import os

ENTRY = """1 LOCK: Reference sheet: front/side/back/3 expressions; anchors never change: round face, amber eyes, black bob+red clip, teal hoodie, cream trousers, red sneakers, 4-head proportions, palette #0F766E/#FFF7E6/#DC2626. 2 SHOT: '[Mika, same face/hair/outfit], [action], [camera: locked 35mm, eye-level], [light: soft window left], [style: flat 2D, thick outline], negative: extra fingers, morphing, text.' 3 CONTINUITY: reuse seed+reference image every shot; same wardrobe/props/background; match cut on action; check clip side/shoe color pre-render. 4 SOUND: one voice profile (girl, 10, bright, medium pace); record dialogue first, 0.3s pauses, lip-sync to waveform, room tone -30dB, music -18dB under voice, SFX only on visible actions. 5 QC: fix flicker/warped hands, upscale 1080x1920, interpolate 24fps, denoise, export H.264 CRF18, AAC 48kHz. TROUBLE: face drifts→stronger reference/lower motion; outfit changes→repeat anchors; voice shifts→reuse profile; noisy→lower music, re-record close."""

# Step guide (what each numbered step is locking down):
#   1 LOCK       - the reference sheet plus checkable anchors (face, hair,
#                  outfit pieces, proportions, exact palette hexes) define
#                  identity once, in terms a later shot can be checked
#                  against instead of vague adjectives.
#   2 SHOT       - a fixed prompt template: same character tag every time,
#                  only [action] changes; camera, light and style slots stay
#                  locked, and the negative list blocks morphing/text.
#   3 CONTINUITY - reusing seed + reference image, wardrobe, props and
#                  background across shots, with a pre-render check of the
#                  easy-to-flip details (clip side, shoe color).
#   4 SOUND      - one voice profile reused for every line, dialogue
#                  recorded first so lip-sync follows the waveform, and
#                  fixed levels (room tone / music under voice) so the mix
#                  does not wander between clips.
#   5 QC         - repair pass (flicker, warped hands), then a single
#                  upscale/fps/export spec so every clip ships identical.
#   TROUBLE      - each known drift symptom mapped to its specific fix,
#                  so a bad shot is corrected, not re-rolled blindly.

# Gate: 1-1000 characters.
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
# Structural checks: all five steps and the troubleshooting line present,
# in order, with the palette anchors intact.
_steps = ["1 LOCK:", "2 SHOT:", "3 CONTINUITY:", "4 SOUND:", "5 QC:", "TROUBLE:"]
_positions = [ENTRY.index(step) for step in _steps]
assert _positions == sorted(_positions), _positions
for anchor in ("#0F766E", "#FFF7E6", "#DC2626", "4-head proportions"):
    assert anchor in ENTRY, anchor
assert ENTRY.rstrip().endswith("re-record close.")


def main() -> None:
    # Prefer the platform output dir; fall back to a local one. Collect the
    # per-directory errors so a total failure says why each attempt failed,
    # instead of a bare "could not write".
    errors = []
    for base in ("/output", "./output"):
        try:
            os.makedirs(base, exist_ok=True)
            with open(os.path.join(base, "entry.txt"), "w", encoding="utf-8") as f:
                written = f.write(ENTRY)
            assert written == len(ENTRY), (written, len(ENTRY))
            return
        except OSError as exc:
            errors.append(f"{base}: {exc}")
            continue
    raise OSError("could not write entry.txt (" + "; ".join(errors) + ")")


if __name__ == "__main__":
    main()
