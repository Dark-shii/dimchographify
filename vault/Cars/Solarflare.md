---
tags:
  - car
  - game-car
status: concept
rarity: Ultra Mythic
rarity_tier: 8
engine: 3-rotor
drivetrain: rear-wheel drive
engine_boost: twin turbos
body_type: hypercar
length: 4.55
width: 2.06
height: 1.06
wheelbase: 2.68
front_overhang: 0.96
ground_clearance: 0.08
nose_height: 0.66
beltline: 0.82
tail_height: 0.9
body_squareness: 2.9
plan_taper_front: 0.7
plan_taper_rear: 0.82
windshield_base: 0.4
roof_front: 0.53
roof_rear: 0.59
rear_base: 0.94
cabin_taper: 0.66
cabin_width: 0.78
wheel_radius: 0.31
wheel_width: 0.31
rim_ratio: 0.75
rim_style: spokes
spoke_count: 10
body_color: "#ff3d00"
metallic: 0.5
roughness: 0.12
rim_color: "#ffd200"
light_color: "#fff1a8"
tail_light_color: "#ff5a00"
---
# Solarflare

**[[Rarities|Ultra Mythic]]** car for the [[Car game]]. Ultra Mythic hypercar in burning red-orange, glowing extra bright.

![[Renders/Solarflare.png]]

## Game stats (starting idea)
- Engine: 3-rotor (see [[Car game#Engine types|Engine types]])
- Drivetrain: rear-wheel drive
- Engine boost: twin turbos

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Solarflare"
```
