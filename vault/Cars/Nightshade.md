---
tags:
  - car
  - game-car
status: concept
rarity: Mythic
rarity_tier: 7
engine: V12
drivetrain: rear-wheel drive
engine_boost: twincharge
body_type: hypercar
length: 4.6
width: 2.04
height: 1.1
wheelbase: 2.7
front_overhang: 0.98
ground_clearance: 0.09
nose_height: 0.66
beltline: 0.84
tail_height: 0.9
body_squareness: 3.0
plan_taper_front: 0.72
plan_taper_rear: 0.84
windshield_base: 0.39
roof_front: 0.52
roof_rear: 0.6
rear_base: 0.92
cabin_taper: 0.68
cabin_width: 0.8
wheel_radius: 0.32
wheel_width: 0.3
rim_ratio: 0.74
rim_style: spokes
spoke_count: 5
body_color: "#121316"
metallic: 0.7
roughness: 0.12
rim_color: "#c4161c"
light_color: "#d7e9ff"
tail_light_color: "#ff0022"
---
# Nightshade

**[[Rarities|Mythic]]** car for the [[Car game]]. Mythic hypercar. Very low and wide, black with red rims. The big jump in power starts here.

![[Renders/Nightshade.png]]

## Game stats (starting idea)
- Engine: V12 (see [[Car game#Engine types|Engine types]])
- Drivetrain: rear-wheel drive
- Engine boost: twincharge

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Nightshade"
```
