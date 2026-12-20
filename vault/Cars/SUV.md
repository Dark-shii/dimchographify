---
tags:
  - car
status: concept
body_type: suv
length: 4.75
width: 1.95
height: 1.78
wheelbase: 2.85
front_overhang: 0.95
ground_clearance: 0.22
nose_height: 0.98
beltline: 1.18
tail_height: 1.12
plan_taper_front: 0.86
plan_taper_rear: 0.92
body_squareness: 5.5
windshield_base: 0.27
roof_front: 0.38
roof_rear: 0.92
rear_base: 0.985
cabin_taper: 0.86
cabin_width: 0.95
wheel_radius: 0.38
wheel_width: 0.26
rim_ratio: 0.6
rim_style: dish
spoke_count: 5
body_color: "#2f4a3a"
metallic: 0.4
roughness: 0.35
rim_color: "#8a8f96"
---
# SUV

Tall and boxy (`body_squareness` 5.5). The roof runs almost to the back (`roof_rear` 0.92) and drops in a near-vertical tailgate because `rear_base` is right at the bumper. High ground clearance and big wheels with flat dish rims.

![[Renders/SUV.png]]

## Design notes
- Boxier sections: [[Body]]
- Every property explained: [[Parameters]]

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car SUV
```
