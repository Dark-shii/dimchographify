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
windshield_base: 0.33
roof_front: 0.47
roof_rear: 0.7
rear_base: 0.83
wheel_radius: 0.33
wheel_width: 0.23
rim_style: spokes
spoke_count: 5
body_color: "#8c1c1c"
---
# {{title}}

What is this car? Who drives it?

![[Renders/{{title}}.png]]

## Design notes
- 

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "{{title}}"
```
