import os

FORMULA = """ONE FORMULA, SAME FACE
Face lock (paste verbatim, never paraphrase): Mara Venn, 31, narrow oval face, high cheekbones, straight dark brows, grey-green eyes, scar through the left eyebrow, chin-length black bob, one silver streak at the right temple, matte olive skin.
Style lock: ink-and-gouache editorial illustration, dry-brush edges, flat shapes; palette only ink black, bone white, ochre, one muted teal. No photorealism, no 3D.
Light lock: one warm window light from camera-left at 45 degrees, soft shadow to the right, rim light only on the silver streak.
Template: [face lock] + [style lock] + [light lock] + wearing [OUTFIT], [ACTION] in [PLACE], [MOOD], medium shot, eye level --seed 4317. Change only the bracketed slots.
Scene 1: raincoat, checking a departure board in a night station, quietly impatient.
Scene 2: baker's apron, tasting soup in a tiled kitchen at dawn, amused.
Scene 3: climbing jacket, tying a rope on a windy ridge, calm.
Checklist: scar left brow? streak right temple? eyes grey-green? light from the left? palette still four colours? Any no: regenerate with the locks re-pasted, scene slots only changed."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORMULA)


if __name__ == "__main__":
    main()
