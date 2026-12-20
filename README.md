# Car Forge

Procedural cars for Blender, designed in an Obsidian vault and mapped with Graphify.

- **Obsidian** (`vault/`): each car is a note in `vault/Cars/`. Its properties (frontmatter) are the design: size, cabin shape, wheels, colors. Open `vault/` as a vault and start at `Home.md`.
- **Blender** (`carforge/`, `scripts/`): a Python package that reads a car note and builds the car: lofted body with wheel arches, cabin, wheels, lights, materials, studio and camera.
- **Graphify**: indexes this code from GitHub so you can ask how the generator fits together (callers, impact of a change).

## Requirements
- Blender 4.2 or newer (tested API targets 4.2 to 5.x)
- Obsidian 1.9 or newer (for Bases)
- Optional: git and a GitHub repository, for Graphify

## Quick start
From this folder:

```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --all
```

Renders go to `vault/Renders/` (each car's note shows its render) and `.blend` files to `blends/`.

Inside Blender's Python console:

```python
import sys; sys.path.insert(0, r"C:\path\to\car-forge")
import carforge; carforge.build_from_note("Sports Coupe")
```

Full guide: `vault/Guides/Generate a car.md`. Every property: `vault/Guides/Parameters.md`.

## Layout
```
carforge/       the generator (spec, vault reader, profiles, body, wheels, details, materials, studio, build)
scripts/        command-line entry point
tests/          checks that run with plain Python (no Blender)
vault/          Obsidian vault: Cars/, Parts/, Guides/, Templates/, Renders/, Cars.base, Pipeline.canvas
blends/         saved .blend files (ignored by git)
```

## Tests
```powershell
python -m unittest discover -s tests
```

## Graphify
1. Put this folder in a GitHub repository and push it.
2. Enable the repository in Graphify (https://app.graphify.com/onboarding) and let it index.
3. Ask Claude things like "what calls `half_width`?" or "what would changing `CarSpec` affect?".
