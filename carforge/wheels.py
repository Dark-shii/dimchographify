"""Wheels: a lathed tire, a dished rim and spokes, shared by all four wheels."""

import math

import bmesh
from mathutils import Matrix

from . import meshbuild as mb
from .body import half_width
from .shapes import rounded_rect

SEGMENTS = 48


def build_wheel_mesh(spec):
    """One wheel mesh. Axle along Y, outer face towards +Y, centre at origin.

    Material slots: 0 tire, 1 rim, 2 trim (dark inside of the rim).
    """
    R, W = spec.wheel_radius, spec.wheel_width
    ri = R * spec.rim_ratio
    bm = bmesh.new()

    # Tire: rounded-rectangle cross-section spun around the axle.
    with mb.FaceTracker(bm).tag(0):
        mb.lathe(bm, rounded_rect(ri * 0.98, R, -W / 2, W / 2, corner=W * 0.28, steps=3), SEGMENTS)

    # Rim: a dish whose face sits a little inside the tire's sidewall.
    face_y = W / 2 - 0.035
    rim_profile = [
        (0.03, face_y),
        (ri * 0.88, face_y),
        (ri * 0.95, W / 2 - 0.004),   # lip
        (ri * 1.0, W / 2 - 0.004),
        (ri * 1.0, -W / 2 + 0.03),
        (0.03, -W / 2 + 0.03),
    ]
    with mb.FaceTracker(bm).tag(2 if spec.rim_style == "spokes" else 1):
        mb.lathe(bm, rim_profile, SEGMENTS)

    with mb.FaceTracker(bm).tag(1):
        # Hub cap
        bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=R * 0.12, radius2=R * 0.16,
                              depth=0.05, matrix=Matrix.Translation((0, face_y + 0.02, 0)) @ _to_y())
        if spec.rim_style == "spokes":
            count = max(3, spec.spoke_count)
            length = ri * 0.9 - R * 0.1
            mid = R * 0.1 + length / 2
            for k in range(count):
                a = 2 * math.pi * k / count
                m = (Matrix.Rotation(a, 4, "Y")
                     @ Matrix.Translation((mid, face_y + 0.012, 0))
                     @ Matrix.Diagonal((length, 0.03, R * 0.13, 1.0)))
                bmesh.ops.create_cube(bm, size=1.0, matrix=m)
        else:
            # flat dish face in rim color
            bmesh.ops.create_cone(bm, cap_ends=True, segments=SEGMENTS, radius1=ri * 0.9, radius2=ri * 0.9,
                                  depth=0.01, matrix=Matrix.Translation((0, face_y + 0.006, 0)) @ _to_y())
    return mb.finish_mesh(bm, f"{spec.name} Wheel")


def _to_y():
    return Matrix.Rotation(math.radians(90), 4, "X")


def build_wheels(spec, collection, mats):
    """Four wheel objects that share one mesh (edit one, all four change)."""
    mesh = build_wheel_mesh(spec)
    for mat in (mats["tire"], mats["rim"], mats["trim"]):
        mesh.materials.append(mat)
    wheels = []
    for label, ax in (("Front", spec.front_axle_x), ("Rear", spec.rear_axle_x)):
        hw = half_width(spec, spec.t_at(ax))
        y = hw - spec.wheel_width / 2 - 0.035
        for side, sign in (("Left", 1), ("Right", -1)):
            obj = mb.new_object(f"{spec.name} Wheel {label} {side}", mesh, collection)
            obj.location = (ax, sign * y, spec.wheel_radius)
            obj.rotation_euler = (0, 0, 0 if sign > 0 else math.pi)  # outer face out
            wheels.append(obj)
    return wheels
