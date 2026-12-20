---
tags:
  - car
status: concept
body_type: coupe
length: 4.3
width: 1.98
height: 1.12
wheelbase: 2.6
front_overhang: 0.9
ground_clearance: 0.1
nose_height: 0.65
beltline: 0.86
tail_height: 0.88
plan_taper_front: 0.76
plan_taper_rear: 0.86
body_squareness: 3.2
windshield_base: 0.37
roof_front: 0.5
roof_rear: 0.6
rear_base: 0.9
cabin_taper: 0.7
cabin_width: 0.84
wheel_radius: 0.33
wheel_width: 0.28
rim_ratio: 0.72
rim_style: spokes
spoke_count: 7
body_color: "#ff6a00"
metallic: 0.4
roughness: 0.18
rim_color: "#1c1d20"
---
# supercar

Low, wide supercar with a short roof that flows down to the tail, a narrow cabin, big black rims and bright orange paint.

![[Renders/supercar.png]]

## Design notes
- 

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "supercar"
```
