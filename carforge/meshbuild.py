"""bmesh helpers: loft cross-sections into a closed solid, lathe profiles."""

import math

import bmesh
import bpy


class FaceTracker:
    """Set material_index on the faces an operation adds to a bmesh."""

    def __init__(self, bm):
        self.bm = bm

    def __enter__(self):
        self.before = set(self.bm.faces)
        return self

    def tag(self, material_index):
        self.material_index = material_index
        return self

    def __exit__(self, *exc):
        idx = getattr(self, "material_index", 0)
        for f in self.bm.faces:
            if f not in self.before:
                f.material_index = idx
        return False


def loft(bm, rings, cap=True):
    """Connect rings of 3D points (same count each) with quads.

    rings: list of lists of (x, y, z). The ends are closed with a fan around
    a centre vertex, which subdivides more cleanly than one big n-gon.
    Returns the new faces.
    """
    vert_rings = [[bm.verts.new(p) for p in ring] for ring in rings]
    faces = []
    n = len(rings[0])
    for ra, rb in zip(vert_rings, vert_rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            faces.append(bm.faces.new((ra[i], ra[j], rb[j], rb[i])))
    if cap:
        for ring_pts, ring in ((rings[0], vert_rings[0]), (rings[-1], vert_rings[-1])):
            cx = sum(p[0] for p in ring_pts) / n
            cy = sum(p[1] for p in ring_pts) / n
            cz = sum(p[2] for p in ring_pts) / n
            centre = bm.verts.new((cx, cy, cz))
            for i in range(n):
                faces.append(bm.faces.new((ring[i], ring[(i + 1) % n], centre)))
    return faces


def lathe(bm, profile, segments, y_offset=0.0):
    """Spin a closed (r, y) profile around the Y axis. Returns new faces."""
    rings = []
    for s in range(segments):
        a = 2 * math.pi * s / segments
        ca, sa = math.cos(a), math.sin(a)
        rings.append([bm.verts.new((r * ca, y + y_offset, r * sa)) for r, y in profile])
    faces = []
    m = len(profile)
    for s in range(segments):
        ra, rb = rings[s], rings[(s + 1) % segments]
        for i in range(m):
            j = (i + 1) % m
            faces.append(bm.faces.new((ra[i], ra[j], rb[j], rb[i])))
    return faces


def finish_mesh(bm, name, smooth=True):
    """Fix normals, write the bmesh to a new mesh datablock and free it."""
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    if smooth:
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    mesh.update()
    return mesh


def new_object(name, data, collection, materials=()):
    obj = bpy.data.objects.new(name, data)
    collection.objects.link(obj)
    if data is not None and hasattr(data, "materials"):
        for mat in materials:
            data.materials.append(mat)
    return obj


def bake_modifiers(obj):
    """Apply all modifiers of obj through the depsgraph (no operator context needed)."""
    bpy.context.view_layer.update()
    depsgraph = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(depsgraph)
    new_mesh = bpy.data.meshes.new_from_object(evaluated)
    old_mesh = obj.data
    name, materials = old_mesh.name, list(old_mesh.materials)
    if len(new_mesh.materials) == 0:
        for mat in materials:
            new_mesh.materials.append(mat)
    obj.modifiers.clear()
    obj.data = new_mesh
    if old_mesh.users == 0:
        bpy.data.meshes.remove(old_mesh)
    new_mesh.name = name
    return obj
