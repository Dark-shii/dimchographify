---
tags:
  - part
code: carforge/body.py
---
# Cabin

The cabin (greenhouse) is a second loft that sits on top of the [[Body]], from `windshield_base` to `rear_base`.

Its top follows **roof_height(t)**: it climbs the windshield from the beltline to `height` at `roof_front`, stays flat (with a small crown) until `roof_rear`, then drops along the back glass to the deck at `rear_base`.

Each station is a trapezoid: `cabin_width` of the body wide at the bottom, and `cabin_taper` times narrower at the roof.

Faces that point up become paint (the roof); the rest become glass. That is why a steep windshield shows as glass and a very flat one starts to look like roof.

| Shape | How |
|---|---|
| Three-box sedan | `rear_base` well before 1 (about 0.8) |
| Fastback | short roof, `rear_base` near 0.9 |
| Hatchback / SUV | long roof, `rear_base` 0.95 or more |

Related: [[Parameters]]
