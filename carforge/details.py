"""Small parts: headlights, taillights, grille and mirrors."""

import bmesh
from mathutils import Matrix

from . import meshbuild as mb
from .body import belt_height, bottom_height, half_width
from .shapes import lerp


def _box(bm, center, size):
    m = Matrix.Translation(center) @ Matrix.Diagonal((size[0], size[1], size[2], 1.0))
    bmesh.ops.create_cube(bm, size=1.0, matrix=m)


def _part(spec, name, boxes, collection, material, bevel=0.015):
    """boxes: list of (center, size). Becomes one bevelled object."""
    bm = bmesh.new()
    for center, size in boxes:
        _box(bm, center, size)
    mesh = mb.finish_mesh(bm, f"{spec.name} {name}", smooth=False)
    obj = mb.new_object(f"{spec.name} {name}", mesh, collection, [material])
    mod = obj.modifiers.new("Bevel", "BEVEL")
    mod.width = bevel
    mod.segments = 3
    return obj


def _end_x(spec, t, inset):
    """X of a point just inside the body surface near a bumper.

    The subdivided body is a little smaller than its cage, so parts are
    pushed in and made deep enough to poke out of the surface.
    """
    return spec.x_at(t) - inset if t < 0.5 else spec.x_at(t) + inset


def build_details(spec, collection, mats):
    parts = []
    # Front: two headlights and a grille between them.
    t = 0.0
    z_lo, z_hi = bottom_height(spec, 0.03), belt_height(spec, 0.03)
    hw = half_width(spec, 0.03)
    x = _end_x(spec, t, 0.10)
    zl = lerp(z_lo, z_hi, 0.72)
    head = [((x, s * hw * 0.62, zl), (0.22, hw * 0.38, (z_hi - z_lo) * 0.16)) for s in (1, -1)]
    parts.append(_part(spec, "Headlights", head, collection, mats["head"]))
    grille = [((x, 0, lerp(z_lo, z_hi, 0.38)), (0.22, hw * 0.95, (z_hi - z_lo) * 0.22))]
    parts.append(_part(spec, "Grille", grille, collection, mats["trim"]))

    # Rear: taillights.
    t = 1.0
    z_lo, z_hi = bottom_height(spec, 0.97), belt_height(spec, 0.97)
    hw = half_width(spec, 0.97)
    x = _end_x(spec, t, 0.10)
    zt = lerp(z_lo, z_hi, 0.75)
    tail = [((x, s * hw * 0.66, zt), (0.22, hw * 0.4, (z_hi - z_lo) * 0.14)) for s in (1, -1)]
    parts.append(_part(spec, "Taillights", tail, collection, mats["tail"]))

    # Side mirrors at the base of the windshield.
    tm = spec.windshield_base + 0.035
    xm = spec.x_at(tm)
    zm = belt_height(spec, tm) + 0.08
    ym = half_width(spec, tm) * spec.cabin_width + 0.07
    mirrors = [((xm, s * ym, zm), (0.09, 0.16, 0.10)) for s in (1, -1)]
    parts.append(_part(spec, "Mirrors", mirrors, collection, mats["paint"], bevel=0.03))
    return parts
