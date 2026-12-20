---
tags:
  - game
---
# Rarities

One car per rarity for the [[Car game]], from Common to Ultra Mythic Overdrive. Higher tiers get lower, wider and flashier, with bigger rims and rarer engines. The jump from [[Grand Tourer|Legendary]] to [[Nightshade|Mythic]] is the big one, matching the power gap in the game notes.

```base
filters:
  and:
    - file.inFolder("Cars")
    - file.hasTag("game-car")
views:
  - type: cards
    name: "By rarity"
    sort:
      - property: rarity_tier
        direction: ASC
    order:
      - file.name
      - rarity
      - engine
      - drivetrain
      - engine_boost
  - type: table
    name: "Stats"
    sort:
      - property: rarity_tier
        direction: ASC
    order:
      - rarity_tier
      - rarity
      - file.name
      - engine
      - drivetrain
      - engine_boost
      - height
      - width
      - wheel_radius
```

| Tier | Rarity | Car | Engine | Drivetrain | Boost |
|---|---|---|---|---|---|
| 1 | Common | [[Pebble]] | I3 | front-wheel drive | none |
| 2 | Uncommon | [[Commuter]] | I4 | front-wheel drive | single turbo |
| 3 | Rare | [[Trailhopper]] | I6 | 4x4 | single turbo |
| 4 | Epic | [[Streetfox]] | I4 | front-wheel drive | twin turbos |
| 5 | Legendary | [[Grand Tourer]] | V8 | rear-wheel drive | supercharger |
| 6 | Ultra Legendary | [[Aurum GT-R]] | Flat-6 | 4x4 | twin turbos |
| 7 | Mythic | [[Nightshade]] | V12 | rear-wheel drive | twincharge |
| 8 | Ultra Mythic | [[Solarflare]] | 3-rotor | rear-wheel drive | twin turbos |
| 9 | Ultra Mythic Overdrive | [[Overdrive X]] | V12 | 4x4 | twincharge |

The engines and boosts are only starting ideas; change them in each car's properties.

![[Renders/Pebble.png|300]] ![[Renders/Commuter.png|300]] ![[Renders/Trailhopper.png|300]]
![[Renders/Streetfox.png|300]] ![[Renders/Grand Tourer.png|300]] ![[Renders/Aurum GT-R.png|300]]
![[Renders/Nightshade.png|300]] ![[Renders/Solarflare.png|300]] ![[Renders/Overdrive X.png|300]]
