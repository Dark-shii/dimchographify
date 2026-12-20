---
tags:
  - game
created: 2026-12-20
author: Dimo
---
# Car game – core system notes

Bare-bones systems for the game, one note per system. New notes get added as new sections.

The cars themselves: [[Rarities]] (one designed and rendered car per rarity).

## Note 1: Core loop – collecting and upgrading cars

### Goal of the game
Collect cars. There are two ways to get them:
- **Conveyor belt**: each player has a conveyor belt on their own side. Cars come down it and the player collects them. The rarer the cars a player owns, the better the chance that rarer (more expensive) cars show up on their belt.
- **Crates**: players buy crates that contain cars. Crates are paid for with money earned on the player's own track, or with normal (non-event) money won on the event track.

### Car rarities
Cars come in 9 rarities, from lowest to highest. See [[Rarities]] for a car of each.

1. Common
2. Uncommon
3. Rare
4. Epic
5. Legendary
6. Ultra Legendary
7. Mythic
8. Ultra Mythic
9. Ultra Mythic Overdrive

**Power gaps**: the jump in strength from the Legendary tiers to Mythic is huge. Each step between the three Mythic tiers (Mythic → Ultra Mythic → Ultra Mythic Overdrive) is half the size of that huge jump.

### Player track (main mechanic)
Every player has their own track. It is one of the main mechanics.
- The track can be upgraded, for example with a ram booster.
- The track can be upgraded to fit more cars on it at once.
- The track can be changed to a different track.

### Patterns
- **Track reset**: every 5 minutes the track resets. All cars go back to the start line and race again at 2× speed for 1 minute.
- **Earning money**: the player earns money while their cars are moving on the track. A car's rarity and upgrades raise how much it earns.
- **Speed follows earnings**: the more money a car makes, the faster it drives on the track.
- **Race finish bonus**: every time a car finishes a race, the player earns a bonus worth 10× that car's money per second. While the player is offline, they get 25% of this bonus.
- **Offline earnings**: while the player is offline, their cars keep earning, but at half the normal rate.
- **AFK play**: players are not disconnected for being idle, so they can stay AFK in the game and keep earning.
- **Ramp** (personal track only): players can put a ramp on their own track to multiply the money they earn. Ramps can't be used on the giant event track.
- **Boost days**: on set days of the week, money or other rewards are boosted.

### Giant event track
One giant track sits in the middle of the map. It comes out during group events.
- Racing on it gives bigger rewards than a personal track.
- Rewards include money and an event currency.

### Car upgrades
Each car can be upgraded. Every upgrade part comes in different rarities. The player can move parts from one car to another, except the engine, which stays with its car.

| Upgrade | What it is | Options | Has rarities |
|---|---|---|---|
| Engine boost | One upgrade slot for all turbo types. The player picks one option for the slot and can switch freely between options they own; unused ones stay in their inventory. | Single turbo, twin turbos, supercharger, twincharge (turbo + supercharger) | Yes, per option |
| Weight reduction | Makes the car lighter | – | Yes |
| Better wheels | Upgraded wheels | – | Yes |
| Vacuum fans | Fans that pull the car to the ground | – | Yes |
| Engine | Each car comes with its own engine, which can't be moved to another car. Each type has pros and cons (see Engine types). | Inline (straight), V, VR, flat (boxer), rotary | Yes, per variant (bigger engine size and more cylinders = rarer; size counts a bit more) |
| Drivetrain | Which wheels get the power. 4x4 and rear-wheel drive give about the same money boost; front-wheel drive gives a smaller one. The boost grows with rarity. | 4x4, rear-wheel drive, front-wheel drive | Yes |

### Engine types
Five engine layouts are available, each with its own strengths and weaknesses. Inline and straight are two names for the same layout. Every variant has its own rarity: the more cylinders it has, the rarer it is (for rotaries, the more rotors). Engine size (displacement) matters too, a little more than the number of cylinders.

| Engine | Variants | Pros | Cons |
|---|---|---|---|
| Inline (straight) | I3, I4, I5, I6 | Simple and cheap to build; easy to work on; I6 runs very smoothly | Long, so hard to fit; tall, with a high center of gravity; less rigid than a V |
| V | V6, V8, V10, V12 | Short and rigid; fits many cylinders for big power | Heavy; more moving parts and friction; costs more; higher center of gravity than a flat |
| VR (narrow V) | VR5, VR6 | Very compact: shorter than an inline-6 and narrower than a V6; one cylinder head saves weight and cost; strong low-end torque and a sporty sound | Uses more fuel than smaller turbo engines with similar power |
| Flat (boxer) | Flat-4, flat-6 | Very low center of gravity; smooth, because opposing pistons cancel each other's vibration | Wide; more parts and cost than an inline |
| Rotary | 2-rotor, 3-rotor | No pistons, so it revs very high and runs smoothly; small and light, with great power for its weight; about 75% fewer moving parts | Poor fuel economy; burns oil on purpose to lubricate seals; apex seals wear out and repairs are costly |

Sources: Car Throttle, Car Throttle on rotaries, SlashGear on boxer vs inline, EngineLabs on the VR6, Consumer Guide on the VR6, Jalopnik on rotaries, Capital One on rotaries

### Open questions
- [ ] Do car rarities and part rarities use the same 9 tiers?
- [ ] How fast does the conveyor belt drop cars?
- [ ] How much money does each rarity tier earn, and how much do upgrades add?
- [ ] Which days are boost days, and what gets boosted (money, crate luck, event currency)?
- [ ] How to keep AFK players connected: Roblox kicks players after 20 minutes idle and gives developers no setting to turn it off (Roblox DevForum). Auto-rejoin workarounds exist, but some reportedly stopped working after Roblox updates (DevForum).

## Note 2: Loop ideas
Loop ideas for the car game, sorted by how often each one repeats: seconds, minutes, a session, and days. They sit around the two loops already in the Patterns section: the 5-minute track reset and the race finish bonus. Engine bonuses and legend combos are left out for now.

**Top picks**: nitro meter, car book, rebirth and friend boost, one at each time scale.

### Fast loops (seconds)
- **Perfect landing**: when a car hits the ramp, the player can tap at the right moment for a "PERFECT!" money multiplier. Active players earn a bit more than AFK players.
- **Overtake pop**: a faster car passing a slower one shoots out a small burst of coins. A player earns it only when their car passes their own cars (see Visit and ghost race).
- **Early in the game**: a car on the belt has a lower chance to fall off if the player doesn't grab it within a few seconds. There is below 0.1 percent chance for a Mythic or higher rarity to drop, if it even appears on the conveyor belt.

### Minute loops (like the track reset)
- **Nitro meter**: a bar fills while cars race. When it is full, the player taps to give every car a 15-second boost. It is ready about every 2 minutes.
- **Belt rush**: every 10 minutes, for 30 seconds, the belt drops cars faster with better rarity odds. A countdown shows on screen.
- **Track weather**: the weather changes every 10 minutes and changes how much money each drivetrain earns.

| Weather | 4x4 | Rear-wheel drive | Front-wheel drive | Other |
|---|---|---|---|---|
| Dirt | Most money | No change | A little less than 4x4 | – |
| Dry | Less than rear-wheel drive | Most money, a bigger boost than 4x4 gets on dirt | A little less than 4x4 | – |
| Rain | – | – | – | Vacuum fans are stronger |

Open question: how big is each weather boost, in numbers?

### Session loops (15–60 minutes)
- **Car book** (collection index): finishing a set, such as all Epic cars, gives a permanent money bonus.
- **Car mastery**: each car earns stars as it finishes races. Every star adds to the mastery, and when the mastery is maxed you unlock extra speed and a special paint. Mastery takes a lot of time, so both the speed and the paint are long-term goals.
- **Sell cars**: players can sell cars they don't want for money.
- **Rebirth** ("Retire your garage"): the player resets money and track upgrades for a permanent multiplier and a new track theme. Rebirth unlocks between mid game and late game, and each rebirth costs more than the last.

### Social loops
- **Friend boost**: +10% money for each friend on the server.
- **Visit and ghost race**: a player walks to a friend's track and races their best car against the friend's. Each player can turn this on or off.
  - When another player's car passes yours, they earn no overtake money. Players earn overtake money only for passing their own cars.
  - Both players get the multiplier of the track they are racing on.
- **Server goal** on the giant event track: everyone's races fill one shared meter. When it is full, the whole server gets the reward.
- **Trading**: the two sides of a trade can differ in value by at most 40%. Cars from crates bought with in-game money can be traded. If crates are ever sold for Robux, the cars from them can't be traded for anything of value.

### Daily and weekly loops
- **Daily login streak**: players get a reward for each day in a row they play. Skipping a day resets the streak to day 1.
- **Weekly featured car**: a new car shows up on the belt every Saturday, with the weekly update.
- **Quests**: for example, "Finish 50 races with a rear-wheel drive car."
- **Free mechanic crate**: a free crate every few hours, on a timer.

> [!warning] Risk
> The EU KIDS Act draft would likely cover daily streaks and login rewards for children (see the psychology research doc). It is still a draft, so check its final text before launch.

### Rare car moment
When a player gets a Mythic, Ultra Mythic or Ultra Mythic Overdrive car from a crate they bought or the conveyor belt, the car glows, and a big sound and coin effect plays. Lower rarities get no big effect, so the moment stays special.
