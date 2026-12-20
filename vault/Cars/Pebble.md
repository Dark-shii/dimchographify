---
tags:
  - car
  - game-car
status: concept
rarity: Common
rarity_tier: 1
engine: I3
drivetrain: front-wheel drive
engine_boost: none
body_type: hatchback
length: 3.7
width: 1.68
height: 1.52
wheelbase: 2.4
front_overhang: 0.72
ground_clearance: 0.15
nose_height: 0.78
beltline: 1.0
tail_height: 1.0
body_squareness: 4.6
windshield_base: 0.28
roof_front: 0.43
roof_rear: 0.86
rear_base: 0.96
cabin_taper: 0.84
cabin_width: 0.95
wheel_radius: 0.29
wheel_width: 0.18
rim_ratio: 0.6
rim_style: dish
spoke_count: 5
body_color: "#d8cfb8"
metallic: 0.0
roughness: 0.45
rim_color: "#9a9ea4"
---
# Pebble

**[[Rarities|Common]]** car for the [[Car game]]. A tiny, cheap city hatch. Tall and narrow, plain steel dish wheels.

![[Renders/Pebble.png]]

## Game stats (starting idea)
- Engine: I3 (see [[Car game#Engine types|Engine types]])
- Drivetrain: front-wheel drive
- Engine boost: none

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Pebble"
```
