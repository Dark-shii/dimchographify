"""Pure-math shape helpers (no bpy): profiles and cross-sections.

Kept free of Blender imports so they can be tested with plain Python.
"""

import math


def clamp(v, lo=0.0, hi=1.0):
    return max(lo, min(hi, v))


def smoothstep(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def piecewise_smooth(t, knots):
    """Smoothly interpolate through (t, value) knots sorted by t."""
    if t <= knots[0][0]:
        return knots[0][1]
    for (t0, v0), (t1, v1) in zip(knots, knots[1:]):
        if t <= t1:
            return lerp(v0, v1, smoothstep((t - t0) / max(t1 - t0, 1e-6)))
    return knots[-1][1]


def superellipse(n_points, half_w, z_bottom, z_top, exponent, top_half_w=None):
    """Closed loop of (y, z) points around a rounded-rectangle cross-section.

    exponent 2 gives an ellipse, larger values get boxier. If top_half_w is
    given, the width blends from half_w at the bottom to top_half_w at the top
    (a trapezoid, used for the cabin).
    """
    zc = (z_bottom + z_top) / 2
    hh = max((z_top - z_bottom) / 2, 1e-4)
    p = 2.0 / exponent
    pts = []
    for i in range(n_points):
        a = 2 * math.pi * i / n_points
        c, s = math.cos(a), math.sin(a)
        y = math.copysign(abs(c) ** p, c)
        z = zc + hh * math.copysign(abs(s) ** p, s)
        w = half_w
        if top_half_w is not None:
            w = lerp(half_w, top_half_w, clamp((z - z_bottom) / (2 * hh)))
        pts.append((w * y, z))
    return pts


def rounded_rect(r0, r1, y0, y1, corner, steps=3):
    """Closed loop of (r, y) points: a rectangle with rounded corners.

    Used as the lathe profile of a tire (r = distance from the axle).
    Points go counter-clockwise in the (r, y) plane.
    """
    corner = min(corner, (r1 - r0) / 2 - 1e-4, (y1 - y0) / 2 - 1e-4)
    centers = [
        (r1 - corner, y0 + corner, -math.pi / 2),  # outer, back
        (r1 - corner, y1 - corner, 0.0),           # outer, front
        (r0 + corner, y1 - corner, math.pi / 2),   # inner, front
        (r0 + corner, y0 + corner, math.pi),       # inner, back
    ]
    pts = []
    for cr, cy, start in centers:
        for k in range(steps + 1):
            a = start + (math.pi / 2) * k / steps
            pts.append((cr + corner * math.cos(a), cy + corner * math.sin(a)))
    return pts
