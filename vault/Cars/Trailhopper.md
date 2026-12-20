---
tags:
  - car
  - game-car
status: concept
rarity: Rare
rarity_tier: 3
engine: I6
drivetrain: 4x4
engine_boost: single turbo
body_type: suv
length: 4.6
width: 1.92
height: 1.82
wheelbase: 2.75
front_overhang: 0.88
ground_clearance: 0.26
nose_height: 1.02
beltline: 1.2
tail_height: 1.16
body_squareness: 6.0
plan_taper_front: 0.9
plan_taper_rear: 0.94
windshield_base: 0.27
roof_front: 0.36
roof_rear: 0.93
rear_base: 0.99
cabin_taper: 0.9
cabin_width: 0.96
wheel_radius: 0.4
wheel_width: 0.28
rim_ratio: 0.56
rim_style: dish
body_color: "#5f6b3a"
metallic: 0.1
roughness: 0.5
rim_color: "#2b2d31"
---
# Trailhopper

**[[Rarities|Rare]]** car for the [[Car game]]. Boxy off-roader: high, square, big tires. Loves dirt weather.

![[Renders/Trailhopper.png]]

## Game stats (starting idea)
- Engine: I6 (see [[Car game#Engine types|Engine types]])
- Drivetrain: 4x4
- Engine boost: single turbo

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Trailhopper"
```
