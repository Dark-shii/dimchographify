"""Generate cars from the Obsidian vault with Blender.

Run from a terminal (Blender in the background, no window):

    blender --factory-startup -b -P scripts/generate_car.py -- --car Sedan
    blender --factory-startup -b -P scripts/generate_car.py -- --all
    blender --factory-startup -b -P scripts/generate_car.py -- --car "Sports Coupe" --engine CYCLES

Each car is rendered to vault/Renders/<name>.png (shown in its note) and
saved to blends/<name>.blend. Options:

    --car NAME     a note in vault/Cars (or a path to any car note)
    --all          every car in vault/Cars
    --no-render    skip the render
    --no-save      skip saving the .blend
    --engine       EEVEE (default) or CYCLES
"""

import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

# Fresh import every run, so code edits are picked up inside a running Blender.
for _name in [m for m in sys.modules if m == "carforge" or m.startswith("carforge.")]:
    del sys.modules[_name]

import bpy  # noqa: E402

import carforge  # noqa: E402
from carforge import vault  # noqa: E402


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser(prog="generate_car")
    p.add_argument("--car", action="append", default=[])
    p.add_argument("--all", action="store_true")
    p.add_argument("--no-render", action="store_true")
    p.add_argument("--no-save", action="store_true")
    p.add_argument("--engine", default="EEVEE")
    return p.parse_args(argv)


def main():
    args = parse_args()
    names = vault.list_cars() if args.all else args.car
    if not names:
        print("Nothing to do: pass --car NAME or --all. Cars in the vault:", ", ".join(vault.list_cars()))
        return 1
    failures = 0
    for name in names:
        try:
            spec = vault.load_spec(name)
        except (ValueError, FileNotFoundError) as err:
            print(f"[carforge] skip {name}: {err}")
            failures += 1
            continue
        if bpy.app.background:
            carforge.clear_scene()  # fresh scene per car on the command line
        carforge.build_car(spec)
        stem = vault.safe_filename(spec.name)
        print(f"[carforge] built {spec.name}")
        if not args.no_render:
            out = carforge.render(os.path.join(vault.RENDERS_DIR, stem + ".png"), args.engine)
            print(f"[carforge] rendered {out}")
        if not args.no_save:
            out = carforge.save(os.path.join(vault.BLENDS_DIR, stem + ".blend"))
            print(f"[carforge] saved {out}")
    return 1 if failures else 0


if __name__ == "__main__":
    code = main()
    if bpy.app.background:
        sys.exit(code)
