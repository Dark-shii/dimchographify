---
tags:
  - car
  - game-car
status: concept
rarity: Ultra Legendary
rarity_tier: 6
engine: Flat-6
drivetrain: 4x4
engine_boost: twin turbos
body_type: coupe
length: 4.6
width: 1.98
height: 1.22
wheelbase: 2.7
front_overhang: 0.92
ground_clearance: 0.1
nose_height: 0.66
beltline: 0.88
tail_height: 0.9
body_squareness: 3.4
plan_taper_front: 0.78
windshield_base: 0.38
roof_front: 0.52
roof_rear: 0.63
rear_base: 0.9
cabin_taper: 0.72
cabin_width: 0.85
wheel_radius: 0.32
wheel_width: 0.29
rim_ratio: 0.72
rim_style: spokes
spoke_count: 7
body_color: "#f2f0ea"
metallic: 0.3
roughness: 0.15
rim_color: "#c9a227"
---
# Aurum GT-R

**[[Rarities|Ultra Legendary]]** car for the [[Car game]]. Track-ready GT: lower and wider than the Grand Tourer, pearl white.

![[Renders/Aurum GT-R.png]]

## Game stats (starting idea)
- Engine: Flat-6 (see [[Car game#Engine types|Engine types]])
- Drivetrain: 4x4
- Engine boost: twin turbos

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Aurum GT-R"
```
