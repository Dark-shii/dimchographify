"""Car body: a lofted lower body with wheel arches, plus the cabin (greenhouse)."""

import bmesh
import bpy

from . import meshbuild as mb
from .profiles import ARCH_SCALE, belt_height, bottom_height, half_width, roof_height  # noqa: F401
from .shapes import lerp, superellipse

BODY_STATIONS = 28
CABIN_STATIONS = 20
RING_POINTS = 20

def _stations(start, end, count):
    return [lerp(start, end, i / (count - 1)) for i in range(count)]


def build_lower_body(spec, collection, mats):
    bm = bmesh.new()
    rings = []
    for t in _stations(0.0, 1.0, BODY_STATIONS):
        x = spec.x_at(t)
        section = superellipse(RING_POINTS, half_width(spec, t), bottom_height(spec, t),
                               belt_height(spec, t), spec.body_squareness)
        rings.append([(x, y, z) for y, z in section])
    with mb.FaceTracker(bm).tag(0):
        mb.loft(bm, rings)
    mesh = mb.finish_mesh(bm, f"{spec.name} Body")
    body = mb.new_object(f"{spec.name} Body", mesh, collection, [mats["paint"], mats["trim"]])

    sub = body.modifiers.new("Smooth", "SUBSURF")
    sub.levels = sub.render_levels = 2

    cutters = build_arch_cutters(spec, collection, mats)
    for cutter in cutters:
        boolean = body.modifiers.new(f"Arch {cutter.name}", "BOOLEAN")
        boolean.operation = "DIFFERENCE"
        boolean.object = cutter
        if hasattr(boolean, "solver"):
            boolean.solver = "EXACT"
        if hasattr(boolean, "material_mode"):
            boolean.material_mode = "TRANSFER"  # arch walls get the trim material
    mb.bake_modifiers(body)
    for cutter in cutters:
        mesh = cutter.data
        bpy.data.objects.remove(cutter)
        bpy.data.meshes.remove(mesh)
    return body


def build_arch_cutters(spec, collection, mats):
    """One cylinder per wheel, cut out of the body to make the wheel arches."""
    r = spec.wheel_radius * ARCH_SCALE
    depth = spec.wheel_width + 0.12 + 0.6  # wheel well + extra beyond the side
    cutters = []
    for label, ax in (("F", spec.front_axle_x), ("R", spec.rear_axle_x)):
        hw = half_width(spec, spec.t_at(ax))
        inner = hw - spec.wheel_width - 0.12   # inner wall of the wheel well
        for side, sign in (("L", 1), ("R", -1)):
            bm = bmesh.new()
            with mb.FaceTracker(bm).tag(1):  # trim material inside the arch
                bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=r, radius2=r, depth=depth)
            # cone is built along Z: turn it to lie along Y
            bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0),
                             matrix=_rot_x_90())
            mesh = mb.finish_mesh(bm, f"cutter {label}{side}", smooth=False)
            obj = mb.new_object(f"cutter {label}{side}", mesh, collection, [mats["paint"], mats["trim"]])
            obj.location = (ax, sign * (inner + depth / 2), spec.wheel_radius)
            obj.hide_render = True
            obj.display_type = "WIRE"
            cutters.append(obj)
    return cutters


def _rot_x_90():
    from mathutils import Matrix
    import math
    return Matrix.Rotation(math.radians(90), 3, "X")


def build_cabin(spec, collection, mats):
    """Greenhouse: roof in paint, the sloped and side faces in glass."""
    bm = bmesh.new()
    rings = []
    eps = 0.04  # sink the cabin into the body so there is no gap
    for t in _stations(spec.windshield_base, spec.rear_base, CABIN_STATIONS):
        x = spec.x_at(t)
        z0 = belt_height(spec, t) - eps
        z1 = max(roof_height(spec, t), z0 + 0.02)
        hw = half_width(spec, t) * spec.cabin_width
        section = superellipse(RING_POINTS, hw, z0, z1, 5.0, top_half_w=hw * spec.cabin_taper)
        rings.append([(x, y, z) for y, z in section])
    mb.loft(bm, rings)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    for f in bm.faces:
        # roof (between the top of the windshield and the top of the back glass) = paint
        t = spec.t_at(f.calc_center_median().x)
        on_roof = spec.roof_front - 0.015 <= t <= spec.roof_rear + 0.015
        f.material_index = 0 if (on_roof and f.normal.z > 0.55) else 1
    mesh = mb.finish_mesh(bm, f"{spec.name} Cabin")
    cabin = mb.new_object(f"{spec.name} Cabin", mesh, collection, [mats["paint"], mats["glass"]])
    sub = cabin.modifiers.new("Smooth", "SUBSURF")
    sub.levels = sub.render_levels = 2
    return cabin
