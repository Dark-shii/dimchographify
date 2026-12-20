---
tags:
  - part
code: carforge/wheels.py
---
# Wheels

One wheel mesh is built and shared by all four wheel objects, so editing it in Blender changes every wheel.

- **Tire**: a rounded rectangle spun around the axle (a lathe), from the rim (`rim_ratio`) out to `wheel_radius`, `wheel_width` wide.
- **Rim**: a dish with a lip. `rim_style: spokes` adds `spoke_count` spokes and a dark dish behind them; `rim_style: dish` gives a flat face in `rim_color`.
- **Placement**: front axle at `front_overhang` behind the bumper, rear axle `wheelbase` further back, tucked just inside the body sides.

## Wheel arches
Each arch is a cylinder `1.18 × wheel_radius` cut out of the [[Body]]. The generator refuses a car whose arch would reach within 5 cm of the hood or trunk deck, and tells you which axle. Fix it with smaller wheels, or a higher `nose_height` / `tail_height`.

Related: [[Parameters]]
