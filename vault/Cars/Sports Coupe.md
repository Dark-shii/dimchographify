---
tags:
  - car
status: concept
body_type: coupe
length: 4.4
width: 1.9
height: 1.2
wheelbase: 2.55
front_overhang: 0.95
ground_clearance: 0.11
nose_height: 0.66
beltline: 0.9
tail_height: 0.88
plan_taper_front: 0.78
plan_taper_rear: 0.86
body_squareness: 3.4
windshield_base: 0.36
roof_front: 0.52
roof_rear: 0.62
rear_base: 0.9
cabin_taper: 0.72
cabin_width: 0.86
wheel_radius: 0.33
wheel_width: 0.27
rim_ratio: 0.7
rim_style: spokes
spoke_count: 10
body_color: "#e0a100"
metallic: 0.3
roughness: 0.2
rim_color: "#2b2d31"
---
# Sports Coupe

Low, wide fastback. The roof is short (`roof_front` 0.52 to `roof_rear` 0.62) and the back glass runs almost to the tail (`rear_base` 0.9), which gives the fastback line. A narrow, tapered cabin (`cabin_width` 0.86, `cabin_taper` 0.72) leaves strong shoulders over the wheels.

![[Renders/Sports Coupe.png]]

## Design notes
- Low nose plus big wheels can make the arches cut through the hood. The generator checks this, see [[Wheels]].
- Every property explained: [[Parameters]]

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Sports Coupe"
```
