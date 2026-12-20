"""Top level: turn a CarSpec (or a car note in the vault) into a Blender car."""

import os

import bpy

from . import body, details, studio, vault, wheels
from .materials import car_materials
from .profiles import shape_problems
from .spec import CarSpec


def car_collection_name(spec):
    return f"Car - {spec.name}"


def build_car(spec: CarSpec, with_studio=True):
    """Build spec into its own collection, replacing an earlier build of the same car.

    Only the car's own collection (and the studio, if with_studio) is touched;
    anything else in the scene is left alone.
    """
    problems = spec.validate() or shape_problems(spec)
    if problems:
        raise ValueError("; ".join(problems))
    name = car_collection_name(spec)
    studio.remove_collection(name)
    coll = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(coll)

    mats = car_materials(spec)
    root = bpy.data.objects.new(spec.name, None)  # empty parent: move the whole car with it
    root.empty_display_type = "ARROWS"
    coll.objects.link(root)

    parts = [body.build_lower_body(spec, coll, mats), body.build_cabin(spec, coll, mats)]
    parts += wheels.build_wheels(spec, coll, mats)
    parts += details.build_details(spec, coll, mats)
    for obj in parts:
        obj.parent = root

    root["carforge_spec"] = str(spec.to_dict())  # keep the recipe on the car
    if with_studio:
        studio.build_studio(spec)
    return root


def build_from_note(name_or_path, with_studio=True):
    """Build a car from its Obsidian note, e.g. build_from_note("Sedan")."""
    return build_car(vault.load_spec(name_or_path), with_studio=with_studio)


def clear_scene():
    """Remove every object (used for fresh command-line runs only)."""
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj)
    for coll in list(bpy.data.collections):
        bpy.data.collections.remove(coll)


def render(path, engine="EEVEE"):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    studio.set_engine(engine)
    scene = bpy.context.scene
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)
    return scene.render.filepath


def save(path):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(path))
    return path
