---
tags:
  - car
  - game-car
status: concept
rarity: Epic
rarity_tier: 4
engine: I4
drivetrain: front-wheel drive
engine_boost: twin turbos
body_type: hatchback
length: 4.1
width: 1.84
height: 1.4
wheelbase: 2.6
front_overhang: 0.82
ground_clearance: 0.12
nose_height: 0.72
beltline: 0.94
tail_height: 0.96
body_squareness: 4.0
windshield_base: 0.31
roof_front: 0.46
roof_rear: 0.8
rear_base: 0.94
cabin_taper: 0.76
cabin_width: 0.9
wheel_radius: 0.32
wheel_width: 0.25
rim_ratio: 0.7
rim_style: spokes
spoke_count: 6
body_color: "#7b2fbf"
metallic: 0.6
roughness: 0.22
rim_color: "#e8e8ea"
---
# Streetfox

**[[Rarities|Epic]]** car for the [[Car game]]. Hot hatch: short, wide and low for a hatch, with big rims.

![[Renders/Streetfox.png]]

## Game stats (starting idea)
- Engine: I4 (see [[Car game#Engine types|Engine types]])
- Drivetrain: front-wheel drive
- Engine boost: twin turbos

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Streetfox"
```
