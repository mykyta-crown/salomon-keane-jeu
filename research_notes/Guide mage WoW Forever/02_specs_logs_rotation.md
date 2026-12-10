# Mage specs in WoW: Forever (December 2026): logs, rankings, tier lists, unlocks and rotations

Research date: 2026-12-10. Scope: World of Warcraft: Forever (patch 1.60.1), not retail Midnight and not Classic Era.

## 0. What WoW Forever is (context check)

### Takeaway
WoW: Forever is a separate "Classic+" game. It is based on vanilla, the level cap is 60, and it launched on 4 November 2026. Its first raids (Barrow Deeps 10, Hyjal Summit 20, Onyxia 40) only opened on 9 December 2026 at 23:00 UTC, the day before this research. All raid data below is therefore from the first ~24 hours.

### Cited Findings
- Announced at BlizzCon 2026 as the "Classic+" project. Launched globally on November 4, 2026. Included with a WoW subscription. Includes new dungeons, 10- and 20-player raids, the Skyborne race and 1000+ new quests. — [Blizzard news](https://worldofwarcraft.blizzard.com/en-us/news/24302093); [GamesRadar](https://www.gamesradar.com/games/world-of-warcraft/world-of-warcraft-forever-is-a-whole-new-wow-game-launching-in-november-thatll-live-alongside-classic-and-vanilla/)
- Level cap is 60 "indefinitely". Raids unlocked globally on Dec 9, 2026 at 23:00 UTC: Barrow Deeps (10-player, Mount Hyjal, new), Hyjal Summit (20-player, Mount Hyjal, new) and Onyxia's Lair (40-player, returning). There are 9 new dungeons (Hall of Thanes, Ruins of Lordaeron, Excavation Site: Wetlands, City of Dalaran, The Drowned City, Krol'dok Stronghold, Alcaz Prison, Blackmaw Hold, Shaper's Terrace) plus ~20 returning Classic dungeons. "Talent trees and specs will be rebalanced, with the intent on making each class viable." Dual spec unlocks at level 40 from class trainers for 50 gold. — [warcraft.wiki.gg: Forever](https://warcraft.wiki.gg/wiki/Forever)
- Only Alliance Skyborne can be mages (Horde Skyborne can be shamans). Mages can now also be Orcs (Horde). — [warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/Forever); [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps)
- No Mythic+/keystone or heroic-dungeon system is mentioned for Forever. The dungeons are standard 5-player content, with no group finder and no summoning stones (per Warcraft Tavern, as cited by the fan site). — [wowforevertierlist.com dungeons (updated 2026-12-08)](https://wowforevertierlist.com/classes/mage/dungeons); [warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/Forever)

### Inferences
- There are no Mythic+ keys, so there is no Raider.IO-style dungeon score to compare. "Dungeon" performance means 5-player AoE/pack damage plus the dungeon bosses.

### Gaps
- The full raid boss list per raid is not given on the wiki page. Boss names below come from the Forever Logs filters only.

## 1. Which logs site covers WoW Forever? (Warcraft Logs partition, exact URLs)

### Takeaway
I found no evidence that Warcraft Logs or Archon support WoW Forever. The site in use is a separate community site, **Forever Logs (foreverlogs.gg)**. It ranks raids per boss for "Phase 2" (the raid phase) and also has a "Dungeons" content filter. Warcraft Logs blocked automated access (bot check), so I could not check it directly.

### Cited Findings
- Forever Logs describes itself as "Combat log analysis for World of Warcraft: Forever… Built by raiders for World of Warcraft: Forever". Uploading only needs `/combatlog`, because gear and talents are recorded in the combat log itself. Rankings are rebuilt every 30 minutes. — [foreverlogs.gg/home](https://foreverlogs.gg/home); [foreverlogs.gg/faq](https://foreverlogs.gg/faq) (accessed 2026-12-10)
- Guild progression on 2026-12-10: best guild "Kränkt" at 3/22 bosses, "Ripbozo" 2/22, and the others 1/22. So only a handful of bosses have kills. — [foreverlogs.gg/home](https://foreverlogs.gg/home)
- Exact per-boss DPS ranking URLs (Phase 2):
  - Hyjal Summit, Bandalar, Summit Guardian: https://foreverlogs.gg/rankings/damage/249790?phase=2&location=Hyjal+Summit
  - Hyjal Summit, Old Gloomlurker: https://foreverlogs.gg/rankings/damage/250070?phase=2&location=Hyjal+Summit
  - Hyjal Summit, Gharalis the Abyssal: https://foreverlogs.gg/rankings/damage/250075?phase=2&location=Hyjal+Summit
  - Ancient of Decay (boss id 250076; listed in the filter, no mage data): https://foreverlogs.gg/statistics?phase=2&boss=250076
  - The Barrow Deeps, Chillhowl: https://foreverlogs.gg/rankings/damage/259867?phase=2&location=The+Barrow+Deeps
  - The Barrow Deeps, Khalith the Dreadspinner: https://foreverlogs.gg/rankings/damage/259902?phase=2&location=The+Barrow+Deeps
  - The Barrow Deeps, Amethrax: https://foreverlogs.gg/rankings/damage/259907?phase=2&location=The+Barrow+Deeps
  - Onyxia's Lair, Onyxia: https://foreverlogs.gg/rankings/damage/10184?phase=2&location=Onyxia%27s+Lair
  - Per-spec statistics, all raid bosses: https://foreverlogs.gg/statistics?phase=2 . Per boss, add `&boss=<id>` (ids above).
  - All rankings: https://foreverlogs.gg/rankings/damage/all-bosses
  — all URLs taken from the rendered site via headless Chromium, 2026-12-10
- Other trackers appear in search results but were not checked: woweternity.com/forever/parse, wow.gg/meta/forever, forevermeta.gg (consensus tier list). — [search results](https://woweternity.com/forever/parse); [forevermeta.gg](https://forevermeta.gg/)
- The Warcraft Logs uploader moved to the "Archon App" in June 2026. No search result mentions WoW Forever support on Warcraft Logs or Archon. — [Seramate](https://seramate.com/news/2026/06/03/warcraft-logs-uploader-archon-transition-1f15f9c2); [archon.gg](https://archon.gg/classic-fresh)

**Access log (sites that did NOT work):**
- `https://www.warcraftlogs.com/`: redirected to `/human-challenge` ("Please confirm that you are a human") in headless Chromium.
- `https://classic.warcraftlogs.com/` and `https://forever.warcraftlogs.com/`: navigation timeout (45 s) in headless Chromium. Unknown whether the subdomain exists.
- Warcraft Logs API v2 (GraphQL): not tried, because no client key was available.
- Archon.gg: no WoW Forever section found by search. Pages not fetched.
- Raider.IO: not relevant (no keystones in Forever). Not fetched.
- Forever Logs JSON API (`/api/...`): direct requests return `{"error":"Forbidden","message":"API access not allowed"}`. I only used the publicly rendered pages.
- Forever Logs "Dungeons" filter: clicking the "Raids → Dungeons" toggle in headless mode did not change the data. **Dungeon per-spec numbers could not be read.**
- Forever Logs per-player ranking tables do not show class/spec in the page text (icons only). So I could not identify the top-50/100 mage parses per boss.

### Inferences
- For this guide, "logs" means Forever Logs. Its sample is tiny (raids have been open for less than 24 hours).

### Gaps
- Whether Warcraft Logs runs a WoW Forever partition is unverified (blocked). Recommend checking manually in a browser.
- No Archon tier list for Forever was found.

## 2. Rankings per spec, boss by boss (raids) and dungeons

### Takeaway
On day 1 of raiding (2026-12-10), **Arcane is the best-performing mage spec in the logs on almost every boss**: it is the top mage on 6 of the 7 bosses with mage data. Frost is surprisingly close in aggregate (avg 498 vs 506), while Fire is last (median 240, but with very few parses). Samples are very small (several Fire/Frost lines are a single parse), so this is an early signal only.

### Cited Findings
Source for all numbers: [Forever Logs statistics, Phase 2](https://foreverlogs.gg/statistics?phase=2), read on 2026-12-10. Settings: "All Percentiles, All Targets (Boss + Adds)". Format: Avg / Median / P25 / P75 / P95 / Max / Min DPS. The site does not show parse counts. Where all values are identical, I infer n = 1.

**All raid bosses combined (rank of the spec by chart order among 29 DPS specs):**
- Arcane: 506 / 451 / 338 / 619 / 973 / 1,031 / 120. Chart order: 10th.
- Frost: 498 / 408 / 377 / 663 / 782 / 782 / 209. Chart order: 7th.
- Fire: 382 / 240 / 167 / 569 / 743 / 743 / 98. Chart order: 16th.
- For context: Demonology Warlock avg 703 / median 580 (1st), Assassination Rogue median 605.

**Per boss (mage rows; position = order on the site's chart):**

| Boss (raid) | Arcane | Fire | Frost | Note |
|---|---|---|---|---|
| Bandalar, Summit Guardian (Hyjal Summit) | 798 / 825 / P95 1,031 (2nd of 29 specs) | 743 (n≈1; 13th) | 650 / 663 / max 782 (14th) | Arcane best |
| Ancient of Decay (Hyjal Summit) | no data | no data | no data | probably no kills yet |
| Old Gloomlurker (Hyjal Summit) | 526 / 520 / max 655 (14th of 24) | 478 (n≈1; 17th) | 408 (n≈1; 19th) | Arcane best |
| Gharalis the Abyssal (Hyjal Summit) | 524 / 449 / max 599 (8th of 15) | none | none | only Arcane logged |
| Chillhowl (Barrow Deeps) | 486 / 532 / max 631 (3rd of 22) | 167 (n≈1; 17th) | none | Arcane best |
| Khalith the Dreadspinner (Barrow Deeps) | listed 15th of 15 (row not captured) | 405 / 240 / max 569 (3rd of 15) | none | Fire best (tiny sample) |
| Amethrax (Barrow Deeps) | 526 / 488 / max 639 (3rd of 17) | none | none | only Arcane logged |
| Onyxia (Onyxia's Lair) | 345 / 332 / max 563 (11th of 28) | 98 (n≈1; 23rd) | 330 / 332 / max 404 (14th) | Arcane ≈ Frost |

- The overall top player in the Forever Logs "DPS All Stars" is "Narelek" (274 pts). A search-result snippet called this a Mage, but I could not see the class on the rendered page. — [foreverlogs.gg/home](https://foreverlogs.gg/home); class attribution from a [search snippet](https://foreverlogs.gg/home) only (unverified)
- Per a search-result snippet only (not verified on the page): the Forever Logs "All Dungeons DPS board includes Arcane, Frost, and Fire Mages in the top 8, led by an Arcane Mage at 1,403 dps". — [foreverlogs.gg (search snippet)](https://foreverlogs.gg/home)

**Tier lists (theorycraft, not logs):**
- Wowhead DPS tier list, by Riyani, updated 2026-12-09, patch 1.60.1: **Fire Mage A, Arcane Mage A, Frost Mage C**. There is no D tier (no spec in D). Method: "theorycrafting by high-ranked PvE players with the aid of simulation data… limited information on available gear… must be taken with a grain of salt." Changelog: 2026-12-03 "Large post-release update"; 2026-12-09 "Pre-raid update following class tuning. Primarily concerns Rogue, Hunter, and Shaman." — [Wowhead DPS tier list](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings)
  - Fire (A): "great damage potential, both in single-target and AOE… lose a lot of damage when there's frequent target swapping, as they have to maintain Improved Scorch… reliance on Heating Up." Variant: Frostfire Bolt 29/22 build, "Damage compared to baseline: -4,3%".
  - Arcane (A): "the best burst out of any Mage spec through Arcane Power, while still being competitive in longer encounters… has the benefit of not having to maintain Improved Scorch, which allows them to more easily target-swap." Variant: Deep Arcane 35/13/3, "-9%".
  - Frost (C): "currently the weakest of the Mage specs… Ice Block, Cold Snap, and Ice Barrier allow Frost to deal with situations the other specs can't… effective AOE through Improved Cone of Cold, even if the days of permanently slowing and AOEing large packs of mobs with Blizzard are gone."
- Other public tier lists (from search snippets; secondary): wow.gg puts Arcane higher, Fire in C and Frost in D; forevermeta.gg's consensus has Fire A, Arcane A, Frost B. — [wow.gg/meta/forever](https://wow.gg/meta/forever); [forevermeta.gg](https://forevermeta.gg/)
- The wowforevertierlist.com dungeon tier list rates all three mage specs **B** for dungeons. It says Arcane is "the strongest for packs" per Warcraft Tavern testing, but with the highest threat (Arcane Explosion). Frost is "the safest for control". — [wowforevertierlist.com dungeons (2026-12-08)](https://wowforevertierlist.com/classes/mage/dungeons)
- Popularity (not performance), per PC Games: level-60 mages are Frost 53.4%, Fire 26.3%, Arcane 20.3%. — [PCGames.de](https://www.pcgames.de/World-of-Warcraft-Spiel-42971/News/WoW-Forever-statistics-specs-level-60-1561449/) (via search snippet)

### Inferences
- The logs (Arcane on top) and Wowhead's theorycraft (Fire = Arcane at A) agree that Arcane is at least co-best. Arcane also avoids Fire's Improved Scorch upkeep and Fire-immunity risk, which matters on multi-target or add fights.
- Frost's aggregate looks inflated relative to its C rank. It may reflect Frostfire-hybrid players being tagged as "Frost", or easy kills. The sample is too small to conclude.
- Fire's poor numbers likely reflect very few parses and the Improved Scorch ramp in short, low-gear kills (Wowhead notes Fire "require[s] a bit of gear and external buffs to get going").

### Gaps
- Parse counts per spec are not shown. Percentile rankings per spec ("rank % vs. same spec") were not accessible.
- Dungeon per-spec log data could not be extracted (filter toggle failed). Only the snippet above is available.
- Top-50/100 mage parse composition (spec, talents, gear) could not be read, because class is not in the page text and the API is forbidden.

## 3. What top mages play (spec, build, key abilities, unique systems)

### Takeaway
I could not identify the builds of the top mage parses from logs. Guide consensus is: the **"Arcane Fire" build (32/16/3)** for Arcane, **Deep Fire (16/32/3)** or **Frostfire hybrid** for Fire. The new core mechanics are Arcane Blast stacks, Missile Barrage, Arcane Wrath, Heating Up (3 stacks → fast Pyroblast) and Fingers of Frost.

### Cited Findings
- Wowhead's recommended Arcane PvE raid and dungeon build: "Arcane sub-spec'ed into Fire is the best option": Improved Fire Blast range, Heating Up → Pyroblast, Missile Barrage, Arcane Wrath, Arcane Meditation, Arcane Blast, and the capstone Arcane Power. Talent calc (Arcane Fire 32/16/3, level 60): https://www.wowhead.com/forever/talent-calc/mage/vgakgd050205203100311531-525000012001-003_t0/2C1bbAChJn0BDFGJkqPrSTv . Other variants are listed on the page (Pure Arcane, Experimental Arcane Fire Hybrid): [calc 2](https://www.wowhead.com/forever/talent-calc/mage/vgakgd050205223101311531-5500003-003_t0/0BDFGHJkqPnrSTv1AB2C1G), [calc 3](https://www.wowhead.com/forever/talent-calc/mage/vgakgd05020520310020153-505002012301-003_t0/2C0BDFGkppJSrT1AChJffKn). Pure Arcane is "useful in a boss that's fully immune to Fire damage". — [Wowhead Arcane talents](https://www.wowhead.com/forever/guide/classes/mage/arcane/talent-builds-pve-dps)
- Wowhead's Fire PvE builds: Deep Fire 16/32/3 (Fireball main, Arcane for mana, spell piercing and Missile Barrage): https://www.wowhead.com/forever/talent-calc/mage/vgakgd0502052001001-55500001230133031-003_t0/1bbb2C1bbChaaaanKJQpSppta0BGDfkffffp . Frostfire build (fire+frost hybrid, "far more locked in"): https://www.wowhead.com/forever/talent-calc/mage/vgakgd-5550000123011303-2035000311113002_t0/2C1BChJaanKpQ2ADkHjPnmS1aaSa . If you run out of mana, move 2 points from Incineration into Master of Elements. — [Wowhead Fire talents](https://www.wowhead.com/forever/guide/classes/mage/fire/talent-builds-pve-dps)
- New and changed Arcane mechanics in Forever:
  - Arcane Blast: 1.5 s cast. Each stack "increas[es] your spell damage by 12% of your Intellect per stack", up to 4 stacks, 18 s from the first application. Each stack increases its own cost by 100%.
  - Missile Barrage: free, faster Arcane Missiles.
  - Arcane Wrath: high-damage projectile, 6 s cooldown, 3.5 s cast.
  - Arcane Meditation: 50% regen while casting.
  - Arcane Mind: +100% crit damage for arcane spells.
  - Incineration: also gives crit to Arcane Blast and Ice Lance.
  - Precision: hit for all schools, 6%.
  - Arcane Subtlety: threat reduction plus 15 spell piercing.
  — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps); [Wowhead Arcane abilities](https://www.wowhead.com/forever/guide/classes/mage/arcane/dps-abilities)
- Frost in Forever adds Ice Lance (big damage on frozen targets). Fingers of Frost makes "your next 2 spells act as if they're frozen". Ice Barrier was redesigned as a "maintenance damage buff". Improved Blizzard was nerfed. — [Wowhead Frost overview](https://www.wowhead.com/forever/guide/classes/mage/frost/overview-pve-dps)
- Races: per Wowhead's initial sims, all mage races "perform within about 0.5% of each other" in PvE. Gnome "Eureka!" is an on-use damage cooldown that can be paired with Combustion or Arcane Power. — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps)

### Inferences
- The logs favour Arcane, and Wowhead's recommended Arcane build is already a Fire hybrid. So the "Arcane Fire" 32/16/3 build is the most likely build used by top Arcane parses, but this is not verified from logs.

### Gaps
- No gear/BiS highlights from top parses (could not read). The BiS guide exists at https://www.wowhead.com/forever/guide/classes/mage/arcane/bis-gear but was not fetched.

## 4. One spec for raid AND dungeon?

### Takeaway
Yes: **Arcane (Arcane Fire build)** is the best single choice for both raid and dungeons as of 2026-12-10. It is A-tier on Wowhead, top mage in the early logs on most bosses, and "the strongest for packs" in dungeons thanks to Arcane Explosion with threat reduced by Arcane Subtlety. Wowhead lists its build as the "PvE raid and dungeon build". Frost is the safer/control option for dungeons. Fire is the raid-only alternative when the fight is single-target and long.

### Cited Findings
- Wowhead's heading for the Arcane Fire build: "BEST ARCANE MAGE PVE RAID AND DUNGEON BUILD". — [Wowhead Arcane talents](https://www.wowhead.com/forever/guide/classes/mage/arcane/talent-builds-pve-dps)
- "While doing dungeons, the AoE feels amazing and is by far the highlight of the specialization, with high threat reduction from Arcane Subtlety, allowing you to use Arcane Explosion as much as you want…" — [Wowhead Arcane overview (author Foolipe)](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps)
- Arcane is "the strongest for packs" (citing Warcraft Tavern testing), but Arcane Explosion has the highest threat. Tanks hold 3–4 targets, so pulls are smaller than in Classic. — [wowforevertierlist.com dungeons](https://wowforevertierlist.com/classes/mage/dungeons)
- Fire's weakness on target-swapping (Improved Scorch upkeep) and Arcane's easier target swapping. — [Wowhead tier list](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings)
- Dual spec is available at level 40 from class trainers for 50 g, so a raid/dungeon split costs little. — [warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/Forever)

### Inferences
- Main Arcane weakness: mana. Wowhead says performance is "tightly dependent on your guild and raid dps" (fight length). In long fights or mana-starved groups, Fire Deep Fire could overtake it. Dual spec (Arcane Fire + Deep Fire, or Arcane + Frost for farming/PvP) is the cheap hedge.

### Gaps
- No log-based dungeon comparison by spec was verified (see §1–2).

## 5. How to obtain/unlock the specs and key abilities

### Takeaway
No special quest is needed for the specs. The key abilities come from **talents** (Arcane Blast, Missile Barrage, Arcane Wrath, Arcane Power, Heating Up, Ice Lance, Fingers of Frost) or from the **class trainer** (Frostfire Bolt at level 40, Frost Blast at level 24). Talents start at level 10 and total 51 points at 60. Dual spec unlocks at level 40 (50 g at the trainer).

### Cited Findings
- Frostfire Bolt: "new trainer spell at level 40". Frost Blast: trainer spell at level 24. Arcane Blast, Arcane Wrath and Missile Barrage are Arcane talents. Ice Lance is a Frost talent "at 11 points". Heating Up is a Fire talent. Mages learn new spells every two levels. Page updated 2026-11-25. — [ConquestCapped mage overview](https://conquestcapped.com/guides/wow-forever/wow-forever-mage-overview/)
- Arcane Blast is listed as "(Talent)" and Arcane Power as "(Talent)". — [Wowhead Arcane abilities](https://www.wowhead.com/forever/guide/classes/mage/arcane/dps-abilities)
- Some talents also have higher spell ranks that must be bought from your trainer after taking the talent. — [Warcraft Tavern trainers (search snippet)](https://www.warcrafttavern.com/forever/guides/class-trainers/)
- Mage class quests: Icy Veins mentions a long level-40 quest chain, unlocked at level 30, that rewards "powerful elemental wands". It is not linked to the specs. — [Icy Veins mage class quests (search snippet)](https://www.icy-veins.com/wow-forever/mage-class-quests)
- Mages who turn in at least one library book learn Study from Research Access. The SoD Comprehension Charm became the mage "Comprehend Scroll" ability. Rune-style puzzles reward other items, not runes. — [warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/Forever)
- Dual spec: level 40, class trainers, 50 g. — [warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/Forever)

### Inferences
- There are no runes or engravings to hunt (unlike Season of Discovery). Unlocking Arcane Fire is simply: reach 60, spend 32/16/3 per the calculator, and buy all spell ranks from the trainer.

### Gaps
- Trainer cost of Frostfire Bolt and the exact talent-row positions for Arcane Wrath, Missile Barrage and Heating Up were not verified on a primary source. Use the [Wowhead Forever talent calc](https://www.wowhead.com/forever/talent-calc/mage).
- No coordinates or NPCs are needed for the spec. The class quest chain (NPC, zone) is not detailed here.

## 6. How to play: rotation, French names, stat priority (Arcane first, then Fire and Frost)

### Takeaway
Arcane Fire is a strict priority: **Pyroblast at 3 Heating Up → Fire Blast on CD → Arcane Missiles on Missile Barrage → Arcane Blast up to 4 stacks → Arcane Wrath → rank-1 Fireball filler** (long fights). Stats: **Hit to 17% → Spell Damage → Crit → Haste → Spell Piercing → Int → Spirit**.

### Cited Findings
**French spell names** (from fr Wowhead link texts; FR guide pages updated 07/12/2026 for Arcane, 05/12/2026 for Fire, 18/11/2026 for Frost) — [FR Arcane rotation](https://www.wowhead.com/forever/fr/guide/classes/mage/arcane/rotation-cooldowns-pve-dps); [FR Fire rotation](https://www.wowhead.com/forever/fr/guide/classes/mage/fire/rotation-cooldowns-pve-dps); [FR Frost overview](https://www.wowhead.com/forever/fr/guide/classes/mage/frost/overview-pve-dps):

| English | French | Spell id |
|---|---|---|
| Pyroblast | Explosion pyrotechnique | 18809 |
| Heating Up | Réchauffement | 400625 / 400624 |
| Fire Blast | Trait de feu | 10199 |
| Arcane Missiles | Projectiles des arcanes | 10212 |
| Missile Barrage | Barrage de projectiles | 400588 |
| Arcane Blast | Déflagration des arcanes | 1239700 |
| Arcane Wrath | Colère des arcanes | 1326079 |
| Fireball | Boule de feu | 133 (rank 1) / 10151 |
| Scorch | Brûlure | 10207 |
| Improved Scorch | Brûlure améliorée | 11095 |
| Flamestrike | Choc de flammes | 10216 |
| Arcane Explosion | Explosion des arcanes | 10202 |
| Blast Wave | Vague explosive | 13021 |
| Fingers of Frost | Doigts de givre | 400647 / 400669 |
| Frostfire Bolt | Éclair de givrefeu | 1237313 |
| Ice Lance | Javelot de glace | 1312002 |
| Ice Barrier | Barrière de glace | 13032 |
| Shatter | Fracasser | 11170 |
| Improved Blizzard | Blizzard amélioré | 11185 |
| Precision | Précision | 29438 |

(Arcane Power, Presence of Mind, Evocation and Combustion were not in the scraped FR link set. Their usual French client names, "Pouvoir des arcanes", "Présence spirituelle", "Évocation" and "Combustion", are unverified for Forever.)

**Arcane (Arcane Fire), single target**, per Wowhead (Foolipe), updated 2026-12-07 — [Wowhead Arcane rotation](https://www.wowhead.com/forever/guide/classes/mage/arcane/rotation-cooldowns-pve-dps):
1. Pyroblast if Heating Up = 3 stacks.
2. Fire Blast on cooldown (gives 1 Heating Up stack, or 2 if it crits).
3. Arcane Missiles if Missile Barrage procs.
4. Arcane Blast up to 4 stacks.
5. Arcane Wrath if off cooldown.
6. Rank-1 Fireball otherwise.

- In fights under 90–120 s you rarely reach step 6. If you do, it is often better to cast Arcane Blast anyway. In fights over 180–240 s, the downranked Fireball helps mana (10–15 casts on average).
- Full Arcane (vs Fire-immune bosses): Missiles on Barrage → Arcane Wrath → Arcane Blast.
- Cooldowns: pre-cast Arcane Wrath, then Arcane Blast to 4 stacks, then Arcane Power, then follow the priority. Use Evocation when near OOM, and cancel it early if the remaining fight is short.
- "Experimental" Arcane Fire hybrid: Scorch upkeep first. It drops Arcane Power and Arcane Wrath for Improved Scorch.
- Arcane Blast stacks "can't be removed – instead it needs to just run out". Aim to end fights at 0 mana. — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps)
- **AoE / dungeons:** Arcane Explosion is the main pack damage. Arcane Subtlety threat reduction makes it spammable with a good tank. Save mana with wand or a single Arcane Blast followed by Missiles or Arcane Wrath between pulls. — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps). Wait for the tank to gather mobs. Use Frost Nova and step back toward the tank if aggro is pulled. — [wowforevertierlist.com dungeons](https://wowforevertierlist.com/classes/mage/dungeons)
- **Stat priority (Arcane)**, near pre-raid: Hit to 17% → Spell Damage → Crit → Haste → Spell Piercing → Intellect → Spirit → Stamina.
  - Crit is amplified by Arcane Mind.
  - Haste is limited (Troll Berserking, Skyborne passive haste racial, a possible Mind Quickening Gem).
  - Spell Piercing replaced Spell Penetration (15 from Arcane Subtlety). Its value at 60 is "not yet confirmed".
  - 1 Int = 15 mana. 59.5 Int = 1% spell crit.
  - Mage Armor and Arcane Meditation each allow 50% regen while casting.
  - Wowhead suggests simming with the wowsims tool.
  — [Wowhead Arcane stat priority](https://www.wowhead.com/forever/guide/classes/mage/arcane/stat-priority-pve-dps)
- **Common mistakes** (per guide text): casting Arcane Blast past 4 stacks (cost +100% per stack); mismanaging mana or going OOM; pulling AoE threat before the tank gathers mobs. — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps); [wowforevertierlist.com](https://wowforevertierlist.com/classes/mage/dungeons)

**Fire (brief)**, per Wowhead, updated 2026-12-05 — [Wowhead Fire rotation](https://www.wowhead.com/forever/guide/classes/mage/fire/rotation-cooldowns-pve-dps):
- Simple Deep Fire rotation: pre-cast Pyroblast → keep Scorch at 5 stacks → Pyroblast at 3 Heating Up → Fire Blast → Arcane Missiles on Missile Barrage → Fireball. Keep 1 Arcane Blast stack for its spell-power buff. You can Scorch instead of Fireball depending on the Fire Blast cooldown (more than 3 s / less than 3 s).
- Frostfire rotation: pre-cast Pyroblast, keep Scorch at 5, Pyroblast at 3 Heating Up.
  - On the 1st Fingers of Frost proc: Pyroblast (if 3 Heating Up), otherwise Frostfire Bolt.
  - On the 2nd proc: Pyroblast with Fire Blast queued ("third Fingers of Frost").
  - Otherwise: Fire Blast, then Frostfire Bolt as filler.
- Cooldowns: Combustion when Scorch is fully stacked and Heating Up is pre-stacked, ideally with trinkets or Power Infusion. Evocation when near OOM.
- Dungeon note: Flamestrike can no longer overlap ranks. Blast Wave is an optional AoE point. — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps); [Wowhead Fire talents](https://www.wowhead.com/forever/guide/classes/mage/fire/talent-builds-pve-dps)

**Frost (brief)** — [Wowhead Frost overview](https://www.wowhead.com/forever/guide/classes/mage/frost/overview-pve-dps):
- Core: Fingers of Frost + Ice Lance burst. Winter's Chill stacks buff Cone of Cold. Fingers of Frost can proc from Improved Blizzard's chill.
- Strengths: survivability and slows (Ice Block, Cold Snap, Ice Barrier), and the safest leveling. Weaknesses: lower burst than Arcane or Fire.
- Wowhead's tier list puts Frost in C (weakest mage spec).

### Inferences
- For a French-speaking player, the Arcane key sequence is: "Explosion pyrotechnique à 3 Réchauffement → Trait de feu → Projectiles des arcanes sur Barrage de projectiles → Déflagration des arcanes (max 4) → Colère des arcanes → Boule de feu rang 1".

### Gaps
- The hit cap is stated as "17%" by Wowhead. How it combines with Precision's 6% is not explained on the page.
- No dedicated Fire or Frost stat-priority page was fetched. They are assumed similar (hit → spell power → crit), but this is unverified.
- There is no Icy Veins or Judgehype/Millenium class guide for Forever in this research (not fetched for time).

## 7. Early-December 2026 mage hotfixes (Fingers of Frost / Frostfire Bolt): confirmed?

### Takeaway
**Confirmed, dated December 1, 2026 (official Blizzard hotfix post).** These are bug fixes that act as nerfs:
- Frostfire Bolt no longer gets **double** benefit from Arcane Blast stacks.
- Fingers of Frost rolls **once per Blizzard wave** instead of once per target hit.
- Pyroblast back-to-back no longer double-dips Heating Up.

They hurt the Frostfire hybrid and Frost AoE most. They are consistent with Wowhead keeping Frost in C and showing Frostfire at −4.3% vs Deep Fire. Arcane Fire is barely affected (only the Pyroblast/Heating Up fix applies).

### Cited Findings
Official notes, December 1, 2026 — [Blizzard: WoW Forever Hotfixes (Dec 9 compilation page)](http://worldofwarcraft.blizzard.com/en-us/news/24315281/wow-forever-hotfixes-december-9-2026); [MMO-Champion mirror of the Dec 1 hotfixes](https://www.mmo-champion.com/content/14738-WoW-Forever-Hotfixes-December-1-2026):
- Arcane: "Fixed an issue where Frostfire Bolt was gaining two times the normal benefit from Arcane Blast stacks."
- Arcane: "Fixed an issue where Blizzard was still rolling for Clearcasting activations at lower ranks and rolling twice on max rank."
- Fire: "Fixed an issue where casting Pyroblast back-to-back caused the second Pyroblast to still benefit from your active Heating Up stacks minus 1."
- Frost: "Fingers of Frost no longer rolls 1 time for every target struck by an Area of Effect. It now rolls 1 time per wave of Blizzard." Developer's note: "There is still a high likelihood that during the entire channeled duration of Blizzard that Fingers of Frost activates, but this will prevent the spamming of the proc while channeling Blizzard."
- PvP: "Frigid Power is now categorized as Magic and can be dispelled."
- Vice describes these changes as part of a strategy addressing "PvP balance concerns, specifically the quick lethality of burst damage". — [Vice](https://www.vice.com/en/article/world-of-warcraft-forever-all-class-and-dungeon-changes-in-december-1-hotfix/) (secondary, via search snippet)

Earlier mage fixes on the same official page:
- Nov 13: Frost Nova is now broken by proc and Blizzard damage.
- Nov 9: Flamestrike ground ticks no longer consume Clearcasting. Arcane Concentration chance now splits across the cast and each bolt.
- Nov 6: Arcane Blast duration fixed to 18 s. Research/Study spell fix.

No raid-tuning mage hotfix was listed. — [Blizzard hotfixes](http://worldofwarcraft.blizzard.com/en-us/news/24315281/wow-forever-hotfixes-december-9-2026)

- A player comment on Wowhead (about 16 days old as of 2026-12-10) mentions "the nerf to the aoe + Fingers having 8sec cooldown". The 8 s cooldown claim is unverified in the official notes. — [Wowhead tier list comments](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings)
- The Improved Blizzard slow is capped at 40% (was 65%), framed as an anti-farming/botting change. — [ConquestCapped via search snippet](https://conquestcapped.com/guides/wow-forever/wow-forever-mage-overview/); [Wowhead Frost overview](https://www.wowhead.com/forever/guide/classes/mage/frost/overview-pve-dps)

### Inferences
- The Dec 1 fixes predate Wowhead's 2026-12-03 "large post-release update", so the current tier list (Fire A / Arcane A / Frost C) already includes them.
- The Frostfire Bolt × Arcane Blast fix removes a bugged synergy (Fire spells using Arcane Blast stacks). This is another reason to prefer Deep Fire or Arcane Fire over the Frostfire hybrid.

### Gaps
- I found no separate hotfix after Dec 1 that further nerfs Fingers of Frost or Frostfire Bolt (for example, the "8 s cooldown" claim). The Dec 4 hotfix forum thread was not read.
