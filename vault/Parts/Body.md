---
tags:
  - part
code: carforge/body.py
---
# Body

The lower body is a **loft**: 28 cross-sections (stations) placed from the front bumper to the rear bumper, joined into one closed mesh.

Each station is a rounded rectangle (a superellipse) whose size comes from three profiles in `carforge/profiles.py`:
- **half_width(t)**: the width, narrowed at the bumpers by `plan_taper_front` and `plan_taper_rear`.
- **belt_height(t)**: the top edge, from `nose_height` up to `beltline` at the windshield, flat along the cabin, then to `tail_height`.
- **bottom_height(t)**: `ground_clearance`, lifted at the bumpers so the ends tuck under.

`body_squareness` sets how round each station is: 2 is an ellipse, 6 is nearly a box.

Then a Subdivision Surface modifier smooths it, and four cylinders are cut out with Boolean modifiers to make the [[Wheels|wheel arches]]. Both modifiers are applied so the body is a plain mesh you can keep editing by hand.

Related: [[Cabin]], [[Parameters]]
