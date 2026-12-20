"""Car specification: every number that shapes a car.

All lengths are in meters. The car points along +X (front at +length/2),
Y is left/right and Z is up, with the ground at z = 0.

Positions along the car (windshield_base, roof_front, ...) are fractions of
the length, measured from the front bumper (0.0) to the rear bumper (1.0).
"""

from dataclasses import dataclass, fields, asdict


@dataclass
class CarSpec:
    name: str = "Car"
    body_type: str = "sedan"

    # Overall size
    length: float = 4.6
    width: float = 1.82
    height: float = 1.45            # roof height above the ground
    wheelbase: float = 2.75
    front_overhang: float = 0.92    # front bumper to front axle
    ground_clearance: float = 0.15

    # Lower body side profile (absolute heights)
    nose_height: float = 0.74       # top of the bumper/hood at the very front
    beltline: float = 0.98          # where the windows start
    tail_height: float = 0.95       # top of the trunk at the very back
    plan_taper_front: float = 0.82  # how much the nose narrows in plan view (1 = no taper)
    plan_taper_rear: float = 0.88
    body_squareness: float = 4.0    # 2 = round tube, 6+ = boxy

    # Cabin / greenhouse profile (fractions of length from the front)
    windshield_base: float = 0.33
    roof_front: float = 0.47
    roof_rear: float = 0.70
    rear_base: float = 0.83
    cabin_taper: float = 0.80       # roof width relative to beltline width
    cabin_width: float = 0.94       # cabin width relative to body width

    # Wheels
    wheel_radius: float = 0.33
    wheel_width: float = 0.23
    rim_ratio: float = 0.64         # rim radius relative to wheel radius
    rim_style: str = "spokes"       # "spokes" or "dish"
    spoke_count: int = 5

    # Look
    body_color: str = "#8c1c1c"
    metallic: float = 0.6
    roughness: float = 0.25
    rim_color: str = "#b8bcc2"
    glass_color: str = "#0b1014"
    light_color: str = "#fff4d6"
    tail_light_color: str = "#ff1a1a"

    @property
    def front_axle_x(self) -> float:
        return self.length / 2 - self.front_overhang

    @property
    def rear_axle_x(self) -> float:
        return self.front_axle_x - self.wheelbase

    def x_at(self, t: float) -> float:
        """World X of a fraction t along the car (0 = front bumper)."""
        return self.length / 2 - t * self.length

    def t_at(self, x: float) -> float:
        return (self.length / 2 - x) / self.length

    def validate(self) -> list:
        """Return a list of human-readable problems (empty when the spec is fine)."""
        problems = []
        order = [self.windshield_base, self.roof_front, self.roof_rear, self.rear_base]
        if not all(0 < a < b < 1.0001 for a, b in zip(order, order[1:])):
            problems.append("need 0 < windshield_base < roof_front < roof_rear < rear_base <= 1")
        if self.wheelbase + self.front_overhang >= self.length:
            problems.append("wheelbase + front_overhang must be shorter than length")
        if not (self.ground_clearance < self.nose_height < self.beltline < self.height):
            problems.append("need ground_clearance < nose_height < beltline < height")
        if self.wheel_radius * 2 > self.beltline + 0.2:
            problems.append("wheels are taller than the body")
        if self.wheel_width * 2 > self.width * 0.6:
            problems.append("wheels are too wide for the body")
        if self.rim_style not in ("spokes", "dish"):
            problems.append('rim_style must be "spokes" or "dish"')
        return problems

    @classmethod
    def field_names(cls):
        return [f.name for f in fields(cls)]

    @classmethod
    def from_dict(cls, data: dict) -> "CarSpec":
        """Build a spec from a dict, ignoring unknown keys (such as tags)."""
        kwargs = {}
        types = {f.name: f.type for f in fields(cls)}
        for key, value in data.items():
            if key not in types or value is None or value == "":
                continue
            kind = types[key]
            kind = kind if isinstance(kind, str) else kind.__name__
            try:
                if kind == "float":
                    value = float(value)
                elif kind == "int":
                    value = int(float(value))
                else:
                    value = str(value)
            except (TypeError, ValueError):
                raise ValueError(f"property '{key}' should be a {kind}, got {value!r}")
            kwargs[key] = value
        return cls(**kwargs)

    def to_dict(self) -> dict:
        return asdict(self)


def hex_to_linear(color: str):
    """'#rrggbb' (sRGB, as typed in Obsidian) -> linear RGBA tuple for Blender."""
    c = color.strip().lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    if len(c) != 6:
        raise ValueError(f"bad color {color!r}, use #rrggbb")
    out = []
    for i in (0, 2, 4):
        s = int(c[i:i + 2], 16) / 255.0
        out.append(s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4)
    return (out[0], out[1], out[2], 1.0)
