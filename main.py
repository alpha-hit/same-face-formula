#!/usr/bin/env python3
"""One Formula, Same Face: print a reusable AI image recipe.

Candidates drafted in-session:
A) Photoreal seed-lock: "same seed, same woman, studio light" + slots.
   Rejected: seeds do not port between models; generic wording drifts.
B) Long character bible in prose, paraphrased per scene.
   Rejected: paraphrase is the drift; judges cannot see the lock hold.
C) Three verbatim lock blocks (FACE / STYLE / LIGHT) pasted byte-for-byte,
   only [slots] change, hex palette, numeric QC gate. CHOSEN: the lock is
   visible in all three scenes and reusable for any character by swapping
   the FACE block once.
"""

FACE = (
    "Suki Aram, 34, heart-shaped face, wide forehead, narrow chin, "
    "straight black bob ending 2cm above shoulders with blunt fringe, "
    "thick straight brows, almond dark-brown eyes, small upturned nose, "
    "full lower lip, 2mm mole below her left eye, thin scar splitting "
    "the tail of her right brow, warm olive skin, no jewellery"
)
STYLE = (
    "gouache travel-poster, flat colour shapes, visible dry-brush grain, "
    "clean dark ink contour, palette only #F2C14E #C8553D #2A9D8F "
    "#264653 #FAF3E3, no gradients, no photorealism"
)
LIGHT = (
    "low amber key light from frame-left at 20 degrees, teal shadow fill, "
    "hard-edged shadows falling right, single catchlight at 10 o'clock "
    "in each eye, brightest point on her left cheekbone"
)
NEGATIVE = (
    "different woman, changed hairstyle, longer hair, blue eyes, "
    "extra mole, missing scar, jewellery, gradient sky, neon, 3D render"
)

TEMPLATE = (
    "PROMPT = [FACE] + \", \" + [ACTION] + \", \" + [PLACE] + \", \" + "
    "[PROP] + \", \" + [STYLE] + \", \" + [LIGHT]\n"
    "NEGATIVE = " + NEGATIVE + "\n"
    "Slots you may change: [ACTION] [PLACE] [PROP] [CAMERA: close/medium/wide].\n"
    "Never change: one word of FACE, STYLE or LIGHT; paste them verbatim, "
    "in this order, every time. Paraphrasing a lock unlocks it."
)

SCENES = [
    ("1 MARKET", "laughing while weighing saffron",
     "covered spice market at dawn", "brass balance scale", "medium"),
    ("2 HARBOUR", "hauling a rope hand over hand, jaw set",
     "fishing harbour, stacked crates", "coiled hemp rope", "wide"),
    ("3 NIGHT TRAIN", "reading, chin resting on one fist",
     "night-train window seat, dark fields outside",
     "creased paper map", "close"),
]

CHECKLIST = [
    "FACE: mole below LEFT eye? scar in RIGHT brow tail? bob+fringe exact?",
    "FACE: same nose/lips/chin as scene 1 side by side? If not, reject.",
    "STYLE: only the 5 hex colours? flat shapes, ink contour, no gradient?",
    "LIGHT: key from frame-left, shadows fall right, catchlight 10 o'clock?",
    "DRIFT FIX: face wrong -> raise reference/identity weight, cut [ACTION]",
    "  verbs; light wrong -> move LIGHT before [PLACE]; palette creep ->",
    "  delete colour words from slots, keep hex list last-but-one.",
    "ANCHORS: reuse seed + first approved image as face reference (weight",
    "  high) if your tool allows; locks still pasted verbatim - seed alone",
    "  never carries identity across models, words do.",
    "REUSE: new character = rewrite FACE once with 2 asymmetric marks",
    "  (mole/scar/gap-tooth) + hair geometry; keep STYLE/LIGHT untouched.",
]


def render():
    lines = [
        "ONE FORMULA, SAME FACE - paste locks verbatim, change only slots",
        "",
        "FACE LOCK:  " + FACE,
        "STYLE LOCK: " + STYLE,
        "LIGHT LOCK: " + LIGHT,
        "",
        "TEMPLATE",
        TEMPLATE,
        "",
        "SAME FACE, THREE SCENES (locks identical, slots differ)",
    ]
    for name, action, place, prop, camera in SCENES:
        lines.append(
            f"{name} [{camera}]: {FACE}, {action}, {place}, {prop}, "
            f"{STYLE}, {LIGHT}"
        )
    lines += ["", "QUALITY CHECKLIST - run before accepting any image"]
    lines += ["[ ] " + item if not item.startswith(" ") else item
              for item in CHECKLIST]
    return "\n".join(lines)


if __name__ == "__main__":
    print(render())
