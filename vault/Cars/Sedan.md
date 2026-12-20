---
tags:
  - car
status: concept
body_type: sedan
length: 4.6
width: 1.82
height: 1.45
wheelbase: 2.75
front_overhang: 0.92
ground_clearance: 0.15
nose_height: 0.74
beltline: 0.98
tail_height: 0.95
plan_taper_front: 0.82
plan_taper_rear: 0.88
body_squareness: 4
windshield_base: 0.33
roof_front: 0.47
roof_rear: 0.7
rear_base: 0.83
cabin_taper: 0.8
cabin_width: 0.94
wheel_radius: 0.33
wheel_width: 0.23
rim_ratio: 0.64
rim_style: spokes
spoke_count: 5
body_color: "#8c1c1c"
metallic: 0.6
roughness: 0.25
rim_color: "#b8bcc2"
---
# Sedan

A classic three-box family sedan: long hood, upright cabin, separate trunk. The trunk comes from `rear_base` (0.83) sitting well before the rear bumper, so the back glass ends and a flat deck follows.

![[Renders/Sedan.png]]

## Design notes
- Shape of the cabin: [[Cabin]]
- Wheels and arches: [[Wheels]]
- Every property explained: [[Parameters]]

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car Sedan
```
