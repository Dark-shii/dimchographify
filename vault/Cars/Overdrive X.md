---
tags:
  - car
  - game-car
status: concept
rarity: Ultra Mythic Overdrive
rarity_tier: 9
engine: V12
drivetrain: 4x4
engine_boost: twincharge
body_type: hypercar
length: 4.7
width: 2.1
height: 1.02
wheelbase: 2.75
front_overhang: 1.0
ground_clearance: 0.07
nose_height: 0.66
beltline: 0.8
tail_height: 0.88
body_squareness: 2.8
plan_taper_front: 0.66
plan_taper_rear: 0.8
windshield_base: 0.41
roof_front: 0.54
roof_rear: 0.59
rear_base: 0.96
cabin_taper: 0.62
cabin_width: 0.76
wheel_radius: 0.31
wheel_width: 0.32
rim_ratio: 0.76
rim_style: spokes
spoke_count: 7
body_color: "#00d5ff"
metallic: 0.8
roughness: 0.1
rim_color: "#15161a"
light_color: "#e0fbff"
tail_light_color: "#ff00aa"
---
# Overdrive X

**[[Rarities|Ultra Mythic Overdrive]]** car for the [[Car game]]. The top car in the game. Lowest, widest and sharpest, in electric cyan.

![[Renders/Overdrive X.png]]

## Game stats (starting idea)
- Engine: V12 (see [[Car game#Engine types|Engine types]])
- Drivetrain: 4x4
- Engine boost: twincharge

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Overdrive X"
```
