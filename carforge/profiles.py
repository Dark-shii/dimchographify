"""The car's shape as functions of t (0 = front bumper, 1 = rear bumper).

Pure math, no bpy, so the shape can be checked with plain Python.
"""

from .shapes import piecewise_smooth, smoothstep

ARCH_SCALE = 1.13  # wheel-arch radius relative to the wheel radius


def half_width(spec, t):
    """Half the body width at t, narrowing towards the bumpers in plan view."""
    hw = spec.width / 2
    front = smoothstep(1 - t / 0.16) ** 1.5
    rear = smoothstep(1 - (1 - t) / 0.14) ** 1.5
    return hw * (1 - (1 - spec.plan_taper_front) * front) * (1 - (1 - spec.plan_taper_rear) * rear)


def belt_height(spec, t):
    """Top of the lower body (hood, beltline, trunk deck)."""
    return piecewise_smooth(t, [
        (0.0, spec.nose_height),
        (spec.windshield_base, spec.beltline),
        (spec.rear_base, spec.beltline),
        (1.0, spec.tail_height),
    ])


def bottom_height(spec, t):
    """Underside: lifted a little at the bumpers so the ends tuck under."""
    lift = 0.10 * (smoothstep(1 - t / 0.08) + smoothstep(1 - (1 - t) / 0.08))
    return spec.ground_clearance + lift


def roof_height(spec, t):
    """Top of the cabin: up the windshield, along the roof, down the back glass."""
    crown = 0.025  # the roof bulges a little in the middle
    mid = (spec.roof_front + spec.roof_rear) / 2
    return piecewise_smooth(t, [
        (spec.windshield_base, belt_height(spec, spec.windshield_base)),
        (spec.roof_front, spec.height - crown),
        (mid, spec.height),
        (spec.roof_rear, spec.height - crown),
        (spec.rear_base, belt_height(spec, spec.rear_base)),
    ])


def shape_problems(spec):
    """Problems that need the profiles (on top of CarSpec.validate)."""
    problems = []
    arch_top = spec.wheel_radius * (1 + ARCH_SCALE)
    for label, x in (("front", spec.front_axle_x), ("rear", spec.rear_axle_x)):
        belt = belt_height(spec, spec.t_at(x))
        if arch_top > belt - 0.05:
            problems.append(f"{label} wheel arch ({arch_top:.2f} m) cuts through the hood/deck "
                            f"({belt:.2f} m): use smaller wheels or a higher nose/tail")
    return problems
