---
tags:
  - part
code: carforge/materials.py
---
# Materials

Each car gets its own set of materials, named after the car (for example `Sedan Paint`), so cars in one file don't overwrite each other.

| Material | From |
|---|---|
| Paint | `body_color`, `metallic`, `roughness`, plus a clear coat |
| Glass | `glass_color`, glossy |
| Trim | dark plastic: grille and the inside of the wheel arches |
| Tire | dark rubber |
| Rim | `rim_color`, metal |
| Headlight / Taillight | `light_color` / `tail_light_color`, glowing |

Colors are typed as hex (`"#8c1c1c"`, in quotes) like any color picker shows them; the code converts them to Blender's linear color.

Small parts (headlights, taillights, grille, mirrors) are in `carforge/details.py`. The floor, lights and camera are in `carforge/studio.py`.

Related: [[Parameters]]
