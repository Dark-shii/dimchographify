---
tags:
  - car
status: concept
body_type: hatchback
length: 4.05
width: 1.76
height: 1.48
wheelbase: 2.55
front_overhang: 0.82
ground_clearance: 0.14
nose_height: 0.76
beltline: 0.98
tail_height: 0.98
plan_taper_front: 0.82
plan_taper_rear: 0.9
body_squareness: 4.2
windshield_base: 0.3
roof_front: 0.45
roof_rear: 0.84
rear_base: 0.95
cabin_taper: 0.8
cabin_width: 0.94
wheel_radius: 0.31
wheel_width: 0.21
rim_ratio: 0.64
rim_style: spokes
spoke_count: 6
body_color: "#1f5fa8"
metallic: 0.5
roughness: 0.3
rim_color: "#c9ccd1"
---
# Hatchback

Short city car. Long roof (`roof_rear` 0.84) with a short, steep hatch, and short overhangs so the wheels sit near the corners.

![[Renders/Hatchback.png]]

## Design notes
- Every property explained: [[Parameters]]

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car Hatchback
```
