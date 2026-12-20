"""Principled BSDF materials, written to work across Blender 4.x and 5.x."""

import bpy

from .spec import hex_to_linear

# Socket names changed between Blender versions; try each in turn.
_SOCKETS = {
    "base_color": ("Base Color",),
    "metallic": ("Metallic",),
    "roughness": ("Roughness",),
    "coat": ("Coat Weight", "Clearcoat"),
    "coat_roughness": ("Coat Roughness", "Clearcoat Roughness"),
    "emission_color": ("Emission Color", "Emission"),
    "emission_strength": ("Emission Strength",),
}


def _principled(mat):
    try:
        if not mat.use_nodes:
            mat.use_nodes = True
    except AttributeError:
        pass  # Blender 5+: materials always use nodes
    nodes = mat.node_tree.nodes
    for node in nodes:
        if node.type == "BSDF_PRINCIPLED":
            return node
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    out = next((n for n in nodes if n.type == "OUTPUT_MATERIAL"), None) or nodes.new("ShaderNodeOutputMaterial")
    mat.node_tree.links.new(bsdf.outputs[0], out.inputs[0])
    return bsdf


def _set(bsdf, key, value):
    for name in _SOCKETS[key]:
        sock = bsdf.inputs.get(name)
        if sock is not None:
            sock.default_value = value
            return


def material(name, color, metallic=0.0, roughness=0.5, coat=0.0, emission=0.0):
    """Get or update a material called name. color is '#rrggbb'."""
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    rgba = hex_to_linear(color)
    mat.diffuse_color = rgba  # viewport solid-mode color
    bsdf = _principled(mat)
    _set(bsdf, "base_color", rgba)
    _set(bsdf, "metallic", metallic)
    _set(bsdf, "roughness", roughness)
    if coat:
        _set(bsdf, "coat", coat)
        _set(bsdf, "coat_roughness", 0.03)
    if emission:
        _set(bsdf, "emission_color", rgba)
        _set(bsdf, "emission_strength", emission)
    return mat


def car_materials(spec):
    """All materials one car needs, named after the car so cars don't clash."""
    p = spec.name
    return {
        "paint": material(f"{p} Paint", spec.body_color, spec.metallic, spec.roughness, coat=1.0),
        "glass": material(f"{p} Glass", spec.glass_color, 0.0, 0.04, coat=1.0),
        "trim": material(f"{p} Trim", "#111214", 0.0, 0.45),
        "tire": material(f"{p} Tire", "#141414", 0.0, 0.85),
        "rim": material(f"{p} Rim", spec.rim_color, 1.0, 0.18),
        "head": material(f"{p} Headlight", spec.light_color, 0.0, 0.1, emission=6.0),
        "tail": material(f"{p} Taillight", spec.tail_light_color, 0.0, 0.2, emission=4.0),
    }
