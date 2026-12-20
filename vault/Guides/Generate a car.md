---
tags:
  - guide
---
# Generate a car

## 1. Design it here
1. Make a note in `Cars/` with the **New car** template (Templates core plugin), or duplicate an existing car.
2. Change its properties. See [[Parameters]] for what each one does.
3. Set `status` to `concept`, `modeling` or `done` to track it in [[Cars.base|the car table]].

## 2. Build it in Blender
Pick one way.

### From a terminal (no Blender window)
Run from the `car-forge` folder. If `blender` is not on your PATH, use the full path, such as `& "C:\Program Files\Blender Foundation\Blender 5.0\blender.exe"`.

```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car Sedan
```
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --all
```

This renders `vault/Renders/<name>.png` (it shows up in the car's note) and saves `blends/<name>.blend`. Add `--engine CYCLES` for a nicer, slower render, or `--no-render` to only save the file.

### Inside Blender
Open the **Scripting** tab, paste this in the Python console and press Enter (change the path to where the project is):

```python
import sys; sys.path.insert(0, r"C:\path\to\car-forge")
import carforge; carforge.build_from_note("Sedan")
```

After editing a note, run `carforge.build_from_note("Sedan")` again: it replaces that car and leaves the rest of the scene alone. After editing the Python code, run `carforge.reload()` first.

### By asking Claude
With Blender open and the Blender MCP add-on connected, ask Claude to "build the Sports Coupe from the vault". Claude runs the same `carforge.build_from_note` code in your open Blender.

## 3. Look at it, then go back to step 1
The render lands in the note. Tweak numbers, regenerate, compare.

Related: [[Home]], [[Code map]]
