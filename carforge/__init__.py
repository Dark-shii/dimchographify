"""carforge: procedural cars for Blender, designed in an Obsidian vault.

Inside Blender (Scripting tab, or the Blender MCP):

    import sys; sys.path.insert(0, r"<path to car-forge>")
    import carforge
    carforge.build_from_note("Sedan")

From a terminal, see scripts/generate_car.py.
"""

from .spec import CarSpec  # noqa: F401  (no bpy needed)
from .vault import list_cars, load_spec  # noqa: F401

try:
    import bpy  # noqa: F401
except ImportError:  # plain Python: only the spec/vault tools are available
    pass
else:
    from .build import build_car, build_from_note, clear_scene, render, save  # noqa: F401


def reload():
    """Re-import every carforge module after editing the code (inside Blender)."""
    import importlib
    import sys
    order = ["spec", "shapes", "profiles", "vault", "meshbuild", "materials", "body", "wheels",
             "details", "studio", "build"]
    for name in order:
        module = sys.modules.get(f"carforge.{name}")
        if module is not None:
            importlib.reload(module)
    importlib.reload(sys.modules["carforge"])
