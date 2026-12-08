"""Milo Animation Formula — scene-locked prompt/workflow formula.

Writes the formula text to /output/entry.txt (see pick_output_path).
Stdlib only. Entry text is capped by the bounty gate at 1000 chars.
"""

import os

def lock_section():
    return ("LOCK (paste verbatim in every prompt): Milo, small orange "
            "tabby, short fur, cream belly, green eyes, pink nose, red "
            "scarf; head 1/3 body; 3D Pixar-style, soft fur, warm rim light.")


def template_section():
    return ("TEMPLATE: [LOCK] + [SHOT] + [ACTION] + [SET: rain, lantern "
            "glow] + [LIGHT: warm amber vs cool blue] + [CAMERA: 24mm, "
            "slow dolly]. Never rewrite LOCK.")


def sound_section():
    return ("SOUND: rain loop -18dB throughout; lantern hum 120Hz sine "
            "-24dB; piano C-E-G, 72bpm; no dialogue, only soft meows.")


def workflow_section():
    return ("WORKFLOW: 1) board 6 scenes 2) stills Midjourney --ar 16:9 "
            "--style raw --chaos 5, seed 4471 3) animate Runway Gen-4, "
            "5s, camera locked, motion 3 4) upscale Topaz 4K 5) grade "
            "DaVinci teal shadows/amber highlights, grain 12 "
            "6) mix Reaper LUFS -14.")


def scenes_section():
    return ("SCENES: 1 Rainy street, Milo finds lantern. 2 First glow. "
            "3 Alley chase, lantern swings. 4 Rooftop, rain eases. "
            "5 Lantern home, warm window. 6 Dawn, Milo asleep by lantern.")


def qc_section():
    return ("QC: every frame passes LOCK check - same cat, same scarf, "
            "same glow; reject drift, regenerate seed 4471.")


def build_entry_text():
    parts = [
        "MILO FORMULA - Scene-Locked",
        lock_section(),
        template_section(),
        sound_section(),
        workflow_section(),
        scenes_section(),
        qc_section(),
    ]
    return "\n".join(parts)


ENTRY_TEXT = build_entry_text()


def pick_output_path():
    """ENTRY_OUT -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt -> cwd."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def run():
    path = pick_output_path()
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY_TEXT)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY_TEXT)
    return path


if __name__ == "__main__":
    run()
