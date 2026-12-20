---
tags:
  - car
  - game-car
status: concept
rarity: Legendary
rarity_tier: 5
engine: V8
drivetrain: rear-wheel drive
engine_boost: supercharger
body_type: coupe
length: 4.85
width: 1.92
height: 1.3
wheelbase: 2.85
front_overhang: 0.92
ground_clearance: 0.12
nose_height: 0.7
beltline: 0.92
tail_height: 0.92
body_squareness: 3.6
windshield_base: 0.4
roof_front: 0.54
roof_rear: 0.68
rear_base: 0.86
cabin_taper: 0.74
cabin_width: 0.86
wheel_radius: 0.34
wheel_width: 0.26
rim_ratio: 0.7
rim_style: spokes
spoke_count: 10
body_color: "#c9a227"
metallic: 0.9
roughness: 0.2
rim_color: "#2b2d31"
---
# Grand Tourer

**[[Rarities|Legendary]]** car for the [[Car game]]. Long-hood GT coupe for crossing continents fast.

![[Renders/Grand Tourer.png]]

## Game stats (starting idea)
- Engine: V8 (see [[Car game#Engine types|Engine types]])
- Drivetrain: rear-wheel drive
- Engine boost: supercharger

## Generate
```powershell
blender --factory-startup -b -P scripts/generate_car.py -- --car "Grand Tourer"
```
