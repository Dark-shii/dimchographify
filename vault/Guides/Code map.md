---
tags:
  - guide
---
# Code map

The generator is a small Python package, `carforge/`, that runs inside Blender. The [[Pipeline.canvas|pipeline canvas]] shows the same thing as a diagram.

| File | Job | Needs Blender? |
|---|---|---|
| `carforge/spec.py` | `CarSpec`: every property, defaults, basic checks, hex colors | no |
| `carforge/vault.py` | Reads car notes' properties from this vault | no |
| `carforge/shapes.py` | Curves and cross-sections (superellipse, rounded rectangle) | no |
| `carforge/profiles.py` | The car's width/height profiles along its length, arch check | no |
| `carforge/meshbuild.py` | Loft, lathe and modifier baking with bmesh | yes |
| `carforge/body.py` | Lower body with wheel arches, and the cabin → [[Body]], [[Cabin]] | yes |
| `carforge/wheels.py` | Tire, rim, spokes, four wheels → [[Wheels]] | yes |
| `carforge/details.py` | Headlights, taillights, grille, mirrors | yes |
| `carforge/materials.py` | Paint, glass, rubber, metal, lights → [[Materials]] | yes |
| `carforge/studio.py` | Floor, lights, camera, render engine | yes |
| `carforge/build.py` | `build_car`, `build_from_note`, `render`, `save` | yes |
| `scripts/generate_car.py` | Command line entry point | yes |
| `tests/test_spec.py` | Checks the no-Blender parts with plain Python | no |

## Graphify
Graphify indexes the code from GitHub and draws its call graph, so you (or Claude) can ask things like "what calls `half_width`?" or "what breaks if I change `CarSpec`?". See the project README for setup.

## Adding a new part
1. Add the properties it needs to `CarSpec` (with defaults) and to [[Parameters]].
2. Write a `build_<part>(spec, collection, mats)` function in a new module.
3. Call it from `build_car` in `carforge/build.py` and parent it to the root.
4. Add a note in `Parts/` explaining it.
