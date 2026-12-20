"""Photo studio: floor, lights, camera and render settings."""

import math

import bpy

from . import meshbuild as mb
from .materials import material

STUDIO = "Car Studio"


def _collection(name, parent=None):
    coll = bpy.data.collections.get(name)
    if coll is None:
        coll = bpy.data.collections.new(name)
        (parent or bpy.context.scene.collection).children.link(coll)
    return coll


def remove_collection(name):
    """Delete a collection and every object in it (only that collection)."""
    coll = bpy.data.collections.get(name)
    if coll is None:
        return
    for obj in list(coll.all_objects):
        data = obj.data
        bpy.data.objects.remove(obj)
        if data is not None and data.users == 0:
            try:
                if isinstance(data, bpy.types.Mesh):
                    bpy.data.meshes.remove(data)
                elif isinstance(data, bpy.types.Light):
                    bpy.data.lights.remove(data)
                elif isinstance(data, bpy.types.Camera):
                    bpy.data.cameras.remove(data)
            except ReferenceError:
                pass
    for child in list(coll.children):
        remove_collection(child.name)
    bpy.data.collections.remove(coll)


def build_studio(spec):
    """(Re)build the studio sized for spec, and point the camera at the car."""
    remove_collection(STUDIO)
    coll = _collection(STUDIO)
    scene = bpy.context.scene

    # Floor
    import bmesh
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=30.0)
    floor = mb.new_object("Floor", mb.finish_mesh(bm, "Floor", smooth=False), coll,
                          [material("Studio Floor", "#b9bbbe", 0.0, 0.55)])

    # Lights: soft key from above, rim sun from behind.
    key = bpy.data.lights.new("Key Light", "AREA")
    key.energy = 1200 * (spec.length / 4.5) ** 2
    key.size = spec.length * 1.6
    key_obj = mb.new_object("Key Light", key, coll)
    key_obj.location = (0.6, -0.8, spec.height + 3.2)

    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 2.5
    sun.angle = math.radians(8)
    sun_obj = mb.new_object("Sun", sun, coll)
    sun_obj.rotation_euler = (math.radians(50), 0, math.radians(140))

    # Camera: three-quarter front view, framed from the car size.
    target = mb.new_object("Camera Target", None, coll)
    target.location = (0, 0, spec.height * 0.42)
    cam = bpy.data.cameras.new("Camera")
    cam.lens = 50
    cam_obj = mb.new_object("Camera", cam, coll)
    dist = spec.length * 1.75
    cam_obj.location = (dist * 0.62, -dist * 0.78, spec.height * 0.95 + 0.4)
    track = cam_obj.constraints.new("TRACK_TO")
    track.target = target
    track.track_axis = "TRACK_NEGATIVE_Z"
    track.up_axis = "UP_Y"
    scene.camera = cam_obj

    # World and render settings.
    world = scene.world or bpy.data.worlds.new("World")
    scene.world = world
    try:
        if not world.use_nodes:
            world.use_nodes = True
    except AttributeError:
        pass
    world.color = (0.55, 0.58, 0.62)
    bg = world.node_tree.nodes.get("Background") if world.node_tree else None
    if bg:
        bg.inputs[0].default_value = (0.55, 0.58, 0.62, 1.0)
        bg.inputs[1].default_value = 0.6
    scene.unit_settings.system = "METRIC"
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    return coll


def set_engine(name="EEVEE"):
    """EEVEE (fast) or CYCLES (slower, more realistic)."""
    scene = bpy.context.scene
    options = ["CYCLES"] if name.upper() == "CYCLES" else ["BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"]
    for option in options:
        try:
            scene.render.engine = option
            break
        except TypeError:
            continue
    if scene.render.engine == "CYCLES":
        scene.cycles.samples = 64
        scene.cycles.use_denoising = True
    elif hasattr(scene, "eevee"):
        scene.eevee.taa_render_samples = 32
    return scene.render.engine
