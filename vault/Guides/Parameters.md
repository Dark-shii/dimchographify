---
tags:
  - guide
---
# Parameters

Every property a car note can have. Anything you leave out uses the default. Lengths are in meters. Positions along the car are **fractions of the length**: 0 is the front bumper, 1 is the rear bumper.

> [!tip] Side view of the positions
> `0 ── windshield_base ── roof_front ═══ roof ═══ roof_rear ── rear_base ── 1`
> front bumper → windshield → flat roof → back glass → trunk/tail

## Size
| Property | Default | What it does |
|---|---|---|
| `length` | 4.6 | Bumper to bumper |
| `width` | 1.82 | Widest point of the body |
| `height` | 1.45 | Top of the roof |
| `wheelbase` | 2.75 | Front axle to rear axle |
| `front_overhang` | 0.92 | Front bumper to front axle |
| `ground_clearance` | 0.15 | Gap under the body |

## Lower body → [[Body]]
| Property | Default | What it does |
|---|---|---|
| `nose_height` | 0.74 | Top of the very front |
| `beltline` | 0.98 | Where the side windows start |
| `tail_height` | 0.95 | Top of the very back |
| `plan_taper_front` | 0.82 | Nose width vs body width (1 = no taper) |
| `plan_taper_rear` | 0.88 | Tail width vs body width |
| `body_squareness` | 4 | 2 = round tube, 6+ = boxy |

## Cabin → [[Cabin]]
| Property | Default | What it does |
|---|---|---|
| `windshield_base` | 0.33 | Bottom of the windshield |
| `roof_front` | 0.47 | Top of the windshield |
| `roof_rear` | 0.70 | End of the flat roof |
| `rear_base` | 0.83 | Bottom of the back glass |
| `cabin_taper` | 0.80 | Roof width vs cabin width at the beltline |
| `cabin_width` | 0.94 | Cabin width vs body width |

## Wheels → [[Wheels]]
| Property | Default | What it does |
|---|---|---|
| `wheel_radius` | 0.33 | Tire outer radius |
| `wheel_width` | 0.23 | Tire width |
| `rim_ratio` | 0.64 | Rim size vs wheel size |
| `rim_style` | spokes | `spokes` or `dish` |
| `spoke_count` | 5 | Number of spokes |

## Look → [[Materials]]
| Property | Default | What it does |
|---|---|---|
| `body_color` | `#8c1c1c` | Paint color (hex, quoted) |
| `metallic` | 0.6 | 0 = solid paint, 1 = metal flake |
| `roughness` | 0.25 | 0 = mirror, 1 = matte |
| `rim_color` | `#b8bcc2` | Rim color |
| `glass_color` | `#0b1014` | Window tint |
| `light_color` | `#fff4d6` | Headlights |
| `tail_light_color` | `#ff1a1a` | Taillights |

Other properties such as `tags`, `status` and `body_type` are for you; `body_type` is only a label.

## Rules the generator checks
- `0 < windshield_base < roof_front < roof_rear < rear_base ≤ 1`
- `ground_clearance < nose_height < beltline < height`
- `wheelbase + front_overhang < length`
- The wheel arch must stay below the hood and trunk deck (see [[Wheels]]).

The code that reads this: `carforge/spec.py` and `carforge/vault.py`.
