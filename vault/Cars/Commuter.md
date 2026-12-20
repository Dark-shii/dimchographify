---
tags:
  - car
  - game-car
status: concept
rarity: Uncommon
rarity_tier: 2
engine: I4
drivetrain: front-wheel drive
engine_boost: single turbo
body_type: sedan
length: 4.5
width: 1.8
height: 1.46
wheelbase: 2.7
front_overhang: 0.9
ground_clearance: 0.15
nose_height: 0.74
beltline: 0.98
tail_height: 0.95
windshield_base: 0.33
roof_front: 0.47
roof_rear: 0.69
rear_base: 0.82
wheel_radius: 0.32
wheel_width: 0.21
rim_ratio: 0.62
rim_style: spokes
spoke_count: 5
body_color: "#7fa7c9"
metallic: 0.5
roughness: 0.3
rim_color: "#b8bcc2"
---
# Commuter

**[[Rarities|Uncommon]]** car for the [[Car game]]. Everyday family sedan with a proper trunk.

![[Renders/Commuter.png]]

## Game stats (starting idea)
- Engine: I4 (see [[Car game#Engine types|Engine types]])
- Drivetrain: front-wheel drive
- Engine boost: single turbo

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Commuter"
```
