# Arcane vs Frost mage in WoW: Forever: theory, tuning, sims, guides and creator verdicts (as of 2026-12-12)

Scope: WoW: Forever (Classic+, patch 1.60.1, build 1.60.1.71346), not retail and not Classic Era/SoD. Raids opened 2026-12-09 23:00 UTC. The user plays Arcane-Fire 32/16/3 (spec 1) and Frost 18/0/33 (spec 2), is pre-raid (ilvl ~57) and has about 7% spell hit against a 17% cap.

This note updates, and does not repeat, the earlier notes in `research_notes/Guide mage WoW Forever/02_specs_logs_rotation.md` and `03_youtube_transcriptions.md` (both written 2026-12-10). Every item is tagged:
- **[MEASURED]**: real raid logs.
- **[SIM]**: simulation output.
- **[OPINION]**: guide, tier list or creator judgment.
- **[OFFICIAL]**: Blizzard post.
- **[DATAMINE]**: game-file change, not announced by Blizzard.

## 1. Mage changes in Forever hotfixes and class tuning (Dec 1 – Dec 12, 2026): exact changes and which spec they hit

### Takeaway
Since Dec 1, Blizzard has shipped **no direct damage tuning for Arcane or Frost**:
- **Dec 1:** bug fixes that act as nerfs, mostly to Frost AoE and Frostfire. Arcane-Fire lost only the bugged Frostfire Bolt double-dip (it does not use Frostfire Bolt) and a Pyroblast fix.
- **Dec 4:** the tier-set rework that gave each spec a 5-piece effect.
- **Dec 10:** a 4-piece tier buff.
- **Dec 11:** low-rank shield buffs for leveling, explicitly with no level-60 power gain.
- **Dec 11, datamine only:** a Winter's Chill change that hits Frost's downranked-Frostbolt stacking.

The Dec 7 and the announced Dec 15 class tuning rounds skip mages entirely. Everything Arcane vs Frost gained or lost since Dec 1 is therefore small, and slightly in Arcane's favour: the T1 5-piece, plus Frost-side nerfs.

### Cited Findings
**Dec 1, 2026 [OFFICIAL]** (already in the baseline; re-checked on the live hotfix page, now titled "WoW: Forever Hotfixes - December 11, 2026"):
- "Fixed an issue where Frostfire Bolt was gaining two times the normal benefit from Arcane Blast stacks." This hits Frostfire hybrids, not the 32/16/3 Arcane-Fire build.
- "Fixed an issue where Blizzard was still rolling for Clearcasting activations at lower ranks and rolling twice on max rank."
- Pyroblast back-to-back no longer keeps Heating Up stacks minus 1. This hits Fire and the Arcane-Fire Pyroblast.
- "Fingers of Frost no longer rolls 1 time for every target struck by an Area of Effect." Frost AoE nerf.
- "Frigid Power is now categorized as Magic and can be dispelled." Frost PvP.
- General: drinks restore 25% more mana.
- Source: [Blizzard hotfix page (24315281)](https://worldofwarcraft.blizzard.com/en-us/news/24315281)

**Dec 3, Dec 4, Dec 7, Dec 8, Dec 9, Dec 10 [OFFICIAL]:** no Mage class lines.
- Dec 4: Hunter damage cuts.
- Dec 7: class tuning for Druid, Paladin, Priest, Rogue and Shaman.
- Dec 8: pets/Warlock, plus a "set bonus and proc bug fixes" section; the only set fix named is Defias Enforcer's Garb.
- Source: [Blizzard hotfix page](https://worldofwarcraft.blizzard.com/en-us/news/24315281)

**Dec 11, 2026 [OFFICIAL]**, Mage section in full:
- "Ice Barrier base points of Ranks 1 and 2 increased by 20% and Rank 3 by 10%. Rank 4 unchanged."
- "Mana Shield base points of Ranks 1-4 increased by 20% and Rank 5 by 8%. Rank 6 unchanged."
- "Fire Ward and Frost Ward base points of Ranks 1-3 increased by 30% and Rank 4 by 15%. Rank 5 unchanged."
- Class-wide dev note: "The intent is to improve leveling gameplay without increasing player power at level 60."
- Source: [Blizzard forum, Kaivax, posted 2026-12-12 01:07](https://us.forums.blizzard.com/en/wow/t/wow-forever-hotfixes-december-11-2026/2403040/24)
- Same day, Alchemy: "Greater Arcane Elixir now requires 2 Dreamfoil (was 3)", which makes a caster consumable cheaper. — [Blizzard hotfix page](https://worldofwarcraft.blizzard.com/en-us/news/24315281)

**Dec 11, 2026 [DATAMINE, not in Blizzard's notes]:**
- Winter's Chill: "Frostbolt's chance is reduced for ranks with shorter base cast times." The per-talent chance (20–100%) is unchanged.
- The fan site labels it a game-file change in build 1.60.1.71346 (Wowhead spell 11180) and gives no Blizzard post for it. — [classicwowforever.com blue tracker](https://classicwowforever.com/blue-tracker/); repeated as a "Frost nerf" by [foreverchanges.pro](https://foreverchanges.pro/patch-notes)
- Context: HitCapped's Dec 10 video description warns that "details like the rank 1 Frostbolt trick can change with any hotfix". — [HitCapped, 2026-12-10](https://www.youtube.com/watch?v=bc6akdsunL4)

**Tier set (T1, Manaflare Regalia), Dec 4 rework, applied by hotfix and absent from the hotfix post:**
- Old 5-piece: "Your Frostfire Bolt spell has a 10% increased chance to trigger Missile Barrage", plus 10% crit during Combustion and a 10% higher Fingers of Frost chance on Frostfire Bolt.
- New 5-piece: "Reduces the cooldown on Arcane Power by 60 sec, causes Combustion to last until you have dealt 4 critical strikes", and +5% chance to trigger Fingers of Frost.
- Blizzard had told Wowhead the earlier bonuses were placeholders. "May not be final."
- Sources: [Seramate, 2026-12-04](https://seramate.com/forever/news/2026/12/04/forever-tier-set-bonus-hotfixes-b4f75df5); [foreverchanges.pro](https://foreverchanges.pro/patch-notes)
- Liljaina's chapters list the full set: 2p +1% hit, 3p Counterspell cooldown, 4p damage vs Elementals, 5p "one for every spec" (Arcane Power every 2 min / Combustion 4 crits / Fingers of Frost +5%). She dates the rework Dec 3. — [Liljaina, 2026-12-09](https://www.youtube.com/watch?v=X9DeZpxHQgs) (from the baseline note)
- Dec 10 [fan site, unverified on Blizzard]: the 4-piece "now also increases magic damage and healing by up to 14", and stats for 6 more Tier 1 pieces were added to the game data. — [foreverchanges.pro](https://foreverchanges.pro/patch-notes). The older datamine shows the 4-piece as only "up to 21 when fighting Elementals". — [timesaver.gg](https://timesaver.gg/tools/wow-forever/bis/tier-sets/mage) (outdated: it still shows the old Frostfire 5-piece)

**Dec 12, 2026 [OFFICIAL]:**
- "WoW Forever Class Tuning Incoming - December 15" covers Paladin, Priest, Shaman and Warrior. **No mage changes.** — [Blizzard forum](https://us.forums.blizzard.com/en/wow/t/2447984/1)
- "WoW Forever Raid Items Update Incoming": expected complete Monday, December 14. "a majority of drops from the raids will be affected". First-half bosses get better "usefulness and utility". Latter-half bosses also get "modest increases to item-levels". No mage, spell hit or tier lines are named. — [Blizzard forum, Kaivax, 2026-12-12](https://us.forums.blizzard.com/en/wow/t/wow-forever-raid-items-update-incoming/2447823/1)

**Earlier Forever-wide redesigns that set the Arcane vs Frost baseline** [OFFICIAL beta/launch notes, as compiled by a fan site]:
- Oct 15: Arcane Wrath added; Winter's Chill "rebuilt around Cone of Cold"; Ice Lance frozen bonus 300% → 200%.
- Nov 2: Arcane Blast cost increase per stack cut from 175% to 100%; its bonus set to 12% of Intellect per stack, 18 s; Ice Lance back to 300% with an 8 s cooldown shared with Fire Blast; Ice Barrier now raises Frost damage; Precision gives up to 6% hit with all spells.
- Source: [wowforevertierlist.com mage page, updated 2026-12-08](https://wowforevertierlist.com/classes/mage)

**Net change tallies** (Forever Meta counts buff lines minus nerf lines since the 1.0 launch on Nov 3): Arcane +0, Frost +1, Fire +1. Since the first beta build: Arcane −1, Frost −4, Fire +1. — [forevermeta.gg Arcane](https://forevermeta.gg/spec/arcane-mage/); [Frost](https://forevermeta.gg/spec/frost-mage/); [Fire](https://forevermeta.gg/spec/fire-mage/) (read 2026-12-12, "current through the Dec 12 hotfixes")

### Inferences
- **Who gained what since Dec 1:**
  - Arcane: the T1 5-piece (Arcane Power on a 2-minute cooldown instead of 3, so one extra Arcane Power per ~6 minutes) is the only real gain. No Arcane spell was touched.
  - Frost: lost Blizzard-driven Fingers of Frost spam (AoE) and, if the datamine holds, downranked-Frostbolt Winter's Chill stacking (single target). It gains only +5% Fingers of Frost chance at T1 5-piece.
- The Dec 11 shield buffs touch ranks the user no longer uses (Ice Barrier rank 4 is unchanged), so they don't matter at 60.
- The Dec 14 raid-item update could change which raid items beat pre-raid gear for both specs. Nothing in it is spec-specific as announced.
- The Dec 15 tuning skips mages. Barring a surprise, the Arcane vs Frost gap measured this week will hold through next week's lockout.

### Gaps
- No official Blizzard text confirms the Dec 11 Winter's Chill change; it is datamine-only. Which Frostbolt ranks are affected, and by how much, is unknown.
- The exact live 4-piece bonus (Elementals-only vs "+14 magic damage") was not verified in an official post or a live tooltip.
- Fire Ward/Frost Ward/Mana Shield top ranks are unchanged per Blizzard. One fan-site datamine lists Mana Shield rank 5 as 480 → 518, consistent with the +8%.

## 2. Simulations and theorycraft: expected Arcane vs Frost gap, hit/crit scaling, mana on long fights

### Takeaway
- **[SIM]** On a single target, the public WoWSims-derived simulators put Arcane about **+14% to +17% over Frost** on 1–2 minute fights.
- **[SIM]** One 3-minute sim (Kovarel) reverses it: **Frost about +5% over Arcane**, with Arcane ranked last of 20. That is the mana/fight-length effect.
- **[SIM]** On 5 targets, Arcane leads every spec in the game (+45% over Frost in MythicSim).
- **[SIM]** Perfect Gaming Weather's Dec 8 sims rank Frost dead last of 20 specs and Arcane 15th.
- **[MEASURED]** Real raid logs show a larger gap than the sims: about **+30% for Arcane** (Section 4).

Theory says "Arcane is clearly better on short fights and AoE, roughly even or slightly worse on long pure-single-target fights". The logs say Arcane wins now.

### Cited Findings
**[SIM] MythicSim mage page** (engine build a667dce, simmed 2026-12-10; engine "updated 9 Dec 2026"; level 60 vs raid boss, 2 min, full raid buffs and consumables):
- Arcane 921 DPS (#14 of 24 DPS specs).
- Fire 915 (#15).
- Frostfire 834 (#21).
- Frost 808 (#23).
- So Arcane ≈ **+14.0% over Frost**.
- Caveat: "Talent values are still being checked against the live game, so numbers can move as fixes land."
- Source: [mythicsim.com/wow-forever/mage](https://mythicsim.com/wow-forever/mage)

**[SIM] ConquestCapped "DPS Sims"** (updated 2026-12-10; three WoWSims-Forever-derived sims):

| Sim | Fight / gear | Arcane | Fire | Frost | Arcane vs Frost |
|---|---|---|---|---|---|
| Kovarel | 3-min single target, pre-raid BiS | 811 (70% of top, #20) | 945 (81%, #12) | 851 (73%, #19) | **−4.7%** |
| MythicSim | 2-min single target, dungeon gear | 945 (78%, #14) | 936 (77%, #15) | 829 (69%, #20) | **+14.0%** |
| SixtySim | 1-min single target, pre-raid gear | 1,109 (86%, #11) | 1,029 (80%, #15) | 949 (74%, #20) | **+16.9%** |
| Average of the three | | 78% of top | 80% of top | 72% of top | |
| MythicSim | 5 targets, 1 min (Dec 10) | 2,025 (#1 of all specs, ~5% ahead of Survival Hunter) | not reported | 1,395 (per search snippet) | **+45%** |

ConquestCapped's own notes: "the 1-minute sim favors burst specs, and Arcane Mage sits 8 to 9 places higher there than in the 3-minute sim". "Arcane Mage leads on five targets." — [ConquestCapped DPS sims](https://conquestcapped.com/guides/wow-forever/dps-sims/). The Frost 5-target figure (1,395) comes only from a search-result summary citing [MythicSim multi-target](https://mythicsim.com/wow-forever/tier-list/multi-target) and was not seen on the page.

**[SIM] Perfect Gaming Weather (PGW), "DPS Tier List After the Dec 4 & Dec 7 Class Tuning"** (published 2026-12-08 21:47 PT):
- Method: own sims from Dec 8, 3,000 repeats each of 4 fights (2 min and 5 min, against 1 boss and against 3 targets).
- Grades are a share of the top spec: S ≥79%, A 70–78%, B 59–69%, C ≤58%.
- The list counts "up from the lowest score to the very top". Chapter order: Frost Mage 1st (= **lowest of 20**), Fire 5th, Arcane 6th (= 15th of 20), then Survival Hunter on top.
- "mages can now use a staff Imbue scroll in the sim."
- Source: [YouTube description](https://www.youtube.com/watch?v=JUKOd3LED88) (read 2026-12-12)
- Forever Meta records PGW's grades as Arcane A, Fire A, Frost B. — [forevermeta Arcane](https://forevermeta.gg/spec/arcane-mage/); [Frost](https://forevermeta.gg/spec/frost-mage/)

**[SIM] PGW, "Every Mage Build in WoW Forever Simmed"** (2026-12-10):
- Method: builds from Icy Veins, Method, Mobalytics, RankedBoost, Wowhead, MythicSim and KaidGames2, each run 3,000 times on MythicSim (1 boss for 2 and 5 min; 3 targets).
- It has a "Which spec should you play" chapter.
- Rotation corrections: Arcane Blast stacks can't be refreshed.
- Caveat: the sims model only "standing in front of a raid boss at level 60".
- Source: [video](https://www.youtube.com/watch?v=-8YdMMzZWHo) (description per the baseline note). **The actual per-build numbers and the verdict could not be read**: the page loaded without its description this session, and captions returned empty.

**[SIM, low reliability] ForeverDB**, per a search summary that cites the PGW inputs:
- Unbuffed: Fire 267.1, Arcane 262.2, Frost 245.1 DPS.
- "Fully buffed": Fire 592.6, Arcane 469.5, Frost 488.7.
- Aggregators give conflicting dates for that data (Nov 1 vs Nov 15), so it is likely stale. Treat as noise. — [foreverdb.net/rankings](https://foreverdb.net/rankings) (not opened; search summary only)

**[SIM, stale] Older MythicSim snapshot (Nov 8):** Arcane 959 DPS (74% of top) vs Frost 741 (57%), i.e. +29%. This predates the Dec 1 fixes. — search summary of [MythicSim](https://mythicsim.com/wow-forever/mage)

**Stat scaling (theory):**
- MythicSim stat order:
  - Arcane: Spell hit > spell damage ≈ intellect > spell crit.
  - Frost: Spell hit > **spell haste** > spell damage > spell crit.
  - Fire: hit > spell damage > crit > int.
  - No numeric weights are given.
  - Source: [MythicSim mage](https://mythicsim.com/wow-forever/mage)
- Forever Codex weights: spell power 1, **1% hit = 11.5 spell power**, Intellect ~0.5 SP for Arcane and "much less for Fire/Frost". Hit cap: "most guides say 17% vs raid bosses, a few say 16%", and Blizzard has published no number. — [Forever Codex, 2026-12-05](https://www.youtube.com/watch?v=uCKEia-lFRY) (description, per the baseline)
- Why Arcane values Intellect:
  - Arcane Blast gives 12% of Intellect as spell damage per stack (×4).
  - Arcane Wrath "hits harder the larger your mana pool".
  - Arcane Mind gives +100% crit damage to Arcane spells.
  - Sources: [wowforevertierlist mage](https://wowforevertierlist.com/classes/mage); [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps) (content per the baseline)
- Hit for Frost: the cap "est de 17 % au total" vs a +3 boss. "Précision à trois points apporte 6 %, il reste donc 11 % à trouver sur l'équipement." — [JudgeHype Frost guide (updated 2026-12-04)](https://wowforever.judgehype.com/article/guide-mage-givre-wow-forever/). Precision is a Frost-tree talent giving "up to 6% hit with all spells". — [wowforevertierlist mage](https://wowforevertierlist.com/classes/mage)
- Frost has "Pas de grand temps de recharge offensif comparable à Combustion ou Pouvoir des arcanes." — [JudgeHype Frost guide](https://wowforever.judgehype.com/article/guide-mage-givre-wow-forever/)

**Mana and fight length:**
- Arcane Blast's cost climbs +100% per stack, and its stacks "can't be removed".
- Wowhead's Arcane-Fire rotation adds a rank-1 Fireball filler for mana on fights over 180–240 s.
- Sources: baseline note, citing [Wowhead Arcane rotation (updated 2026-12-07)](https://www.wowhead.com/forever/guide/classes/mage/arcane/rotation-cooldowns-pve-dps)
- [OPINION] "Arcane sits in B for raids because Arcane Blast's mana cost climbs with every stack, and long boss fights expose that faster than anything else… Drinks restore 25% more mana since December 1, which helps between pulls but not mid-fight." — [wowforevertierlist mage, 2026-12-08](https://wowforevertierlist.com/classes/mage)

### Inferences
- **Size of the theoretical gap:**
  - Short single-target boss (≤2 min): Arcane about +14–17% over Frost.
  - 3+ minute single-target boss: about −5% to +0% (one sim only, Kovarel).
  - 3–5 target add fights: Arcane far ahead (Arcane Explosion).
  - The size of the long-fight reversal depends on whether a sim models rank-1 Fireball mana filler, consumables (Major Mana Potion, Dark Rune), Evocation and Mana Shield/Mage Armor regen. Those details aren't public.
- **Hit, for the user:**
  - Both of the user's builds very likely include 3 points of Precision. The Frost 18/0/33 build certainly can; the Arcane-Fire 32/16/3 calc ends in "-003", consistent with 3 Frost points.
  - If the "7%" is gear hit, the user is at ~13% total and ~4% short of the 17% cap. If 7% is the total, they're ~10% short. That shortfall costs both specs roughly the same percentage.
  - Arcane loses a bit more on a miss: a missed Arcane Blast still costs escalating mana.
  - At 11.5 SP per 1% hit, every hit point up to the cap is the best stat for both specs.
- **Scaling into raid gear:** Arcane gains from Intellect (stacks, Wrath, mana pool) and from crit (+100% crit damage via Arcane Mind). Frost leans on haste and spell power. Neither public sim publishes a raid-BiS profile, so "which scales better into T1" can't be quantified. The T1 5-piece favours Arcane (Section 3).

### Gaps
- PGW's per-build mage numbers (the Dec 10 sim video) and its "Which spec should you play" verdict were not readable (no description loaded; captions empty).
- No sim publishes Arcane vs Frost on 5-minute single target with explicit mana modelling, or at raid/T1 gear.
- The Frost 5-target number and Fire's multi-target numbers come only from search snippets.
- The WoWSims Forever tool itself (Wowhead and Liljaina use it) was not run here.

## 3. Gear scaling: pre-raid vs raid, hit cap, T0.5 and T1 bonuses per spec

### Takeaway
- **Hit cap:** both specs share the same 17% raid hit cap (16% per a minority of guides, no official number). Hit is the top stat for both.
- **T1 Manaflare Regalia** is the same cloth set for all mage specs. Its 5-piece is spec-split since Dec 4:
  - Arcane: −60 s Arcane Power, a big DPS cooldown gain.
  - Frost: only +5% Fingers of Frost chance.
- **T0.5:** creators say "Arcane keeps the set" while Fire/Frost swap pieces for school-specific greens.

Gear trends therefore widen Arcane's lead rather than close it.

### Cited Findings
- T1 2p +1% hit, 3p Counterspell −5 s, 4p damage vs Elementals (possibly now also +14 magic damage since Dec 10), 5p as in Section 1. — [Seramate](https://seramate.com/forever/news/2026/12/04/forever-tier-set-bonus-hotfixes-b4f75df5); [foreverchanges.pro](https://foreverchanges.pro/patch-notes); [Liljaina 2026-12-09](https://www.youtube.com/watch?v=X9DeZpxHQgs)
- T0.5 [OPINION]:
  - "The last Tier 0.5 stage isn't worth wearing"; "Arcane Keeps the Set".
  - Green "of Fiery/Frozen Wrath" items beat dungeon blues in five slots for Fire and Frost.
  - "Frostfire Bolt uses whichever of your Fire or Frost damage is higher."
  - Sources: [Forever Codex, 2026-12-05](https://www.youtube.com/watch?v=uCKEia-lFRY); [Forever Codex short, 2026-12-07](https://www.youtube.com/watch?v=kBUMLSxU4V8) (descriptions, per the baseline)
- Venruki: "You DON'T Need Full Tier 0.5 To Raid". — [Venruki, 2026-12-07](https://www.youtube.com/watch?v=F_AIX2o4AIQ) (title)
- Raid loot improvements are scheduled for Dec 14 (Section 1).

### Inferences
- **Value of the T1 5-piece:**
  - Arcane: Arcane Power on a 2-minute cooldown fits the 2-minute Arcane Blast/consumable windows. On a 4–5 minute boss it adds one extra Arcane Power. That is a meaningful percentage, though no sim quantifies it.
  - Frost: +5% Fingers of Frost proc chance is a modest increase to Ice Lance frequency.
- **School damage on gear:** Arcane-Fire's two schools and Frost's one school both prefer plain "+spell damage" raid items over school-specific ones. Frost can use "of Frozen Wrath" greens, which Arcane-Fire cannot use fully.

### Gaps
- No numeric DPS value for any set bonus per spec.
- T0.5 set bonuses (Magister's/Sorcerer's upgrades) per spec were not re-fetched this session.

## 4. Measured raid data vs theory (what the logs say on Dec 10–12)

### Takeaway
**[MEASURED]** In real raid kills, Arcane beats Frost by about **23–31% depending on the metric**:
- Top-50 parse medians: 680 vs 518 DPS.
- All-parse medians: 490 vs 381.

Arcane is ranked #10 of 20 DPS specs, Fire #17 and Frost #19. This is larger than the sim gap, so the logs don't reveal a hidden Frost advantage.

### Cited Findings
**Forever Meta "Raid meters"** ("Raw DPS… from 22,934 ranked parses on Warcraft Logs across 3 raids, read 2 days ago"; median of each spec's top 50 parses per boss, averaged over bosses; read 2026-12-12):

| Spec | DPS | % of top spec | Rank | Bosses |
|---|---|---|---|---|
| Arcane | 680 | 82% | #10 of 20 | 14 |
| Fire | 594 | 72% | #17 | 11 |
| Frost | 518 | 63% | #19 | 9 |

- So Arcane ≈ **+31% over Frost**.
- Per raid:

| Raid | Arcane | Frost | Arcane vs Frost |
|---|---|---|---|
| Barrow Deeps | 618 (#9) | 416 (#18) | +49% |
| Hyjal Summit | 710 (#13) | 560 (#19) | +27% |
| Onyxia's Lair | 755 (#1 of all specs) | 614 (#13) | +23% |

- Top spec overall: Subtlety Rogue 826.
- Sources: [forevermeta.gg/performance](https://forevermeta.gg/performance/); [Arcane](https://forevermeta.gg/spec/arcane-mage/); [Frost](https://forevermeta.gg/spec/frost-mage/)

**Forever Logs** (phase 2, all bosses, all percentiles, boss + adds; read 2026-12-12, figures as Avg / Median / P25 / P75 / P95 / Max):
- Arcane: 507 / 490 / 359 / 611 / 909 / 1,181.
- Fire: 440 / 439 / 307 / 529 / 769 / 927.
- Frost: 412 / 381 / 306 / 476 / 706 / 969.
- So Arcane leads Frost by +23% (average), +29% (median) and +29% (P95).
- Chart order: Arcane 12th, Fire 19th, Frost 20th of the DPS specs.
- Progress: best guild 4/22 bosses.
- On Dec 10 (baseline) the same site had Arcane avg 506 vs Frost 498. Frost's early near-parity has disappeared as samples grew.
- Source: [foreverlogs.gg/statistics?phase=2](https://foreverlogs.gg/statistics?phase=2); [foreverlogs.gg/home](https://foreverlogs.gg/home)

**Popularity:** level-60 mages were Frost 53.4%, Fire 26.3%, Arcane 20.3%. — [PCGames.de](https://www.pcgames.de/World-of-Warcraft-Spiel-42971/News/WoW-Forever-statistics-specs-level-60-1561449/) (search snippet, per the baseline)

### Inferences
- The measured gap (~+30%) is twice the short-fight sim gap (~+15%). Likely reasons:
  - Early raid bosses die fast (gear is pre-raid, progress is ≤4/22), so fights favour burst and the Arcane Power window.
  - Add/cleave phases reward Arcane Explosion.
  - Many "Frost" logs are leveling/farming specs or less-geared players. The most popular spec has the most casual parses.
  - The third point is a selection effect. It inflates the median gap more than the top-50 gap, yet the top-50 gap is still +31%, so it doesn't explain the whole difference.
- The theoretical long-fight reversal (Kovarel 3-minute) has not shown up in any log aggregate yet.

### Gaps
- Fight durations per boss are not shown, so the mana/long-fight question can't be tested on logs.
- Whether Forever Meta's "Warcraft Logs" source is the same data as Forever Logs is unclear. The baseline could not confirm Warcraft Logs supports Forever (bot check). Forever Meta states it reads Warcraft Logs.
- Parse counts per spec are not shown on either site.

## 5. Wowhead and fan guides, tier lists (raid) with dates

### Takeaway
Every tier list puts **Arcane above Frost for raid**, by one or two letters. None ranks Frost above Arcane in PvE.

| Source | Date | Arcane | Frost | Fire |
|---|---|---|---|---|
| Wowhead DPS tier list (Riyani) | 2026-12-09 | A | C | A |
| Forever Meta consensus PvE | 2026-12-12 | A | B | A |
| wowforevertierlist.com raid list | 2026-12-08 | B | C | A |
| JudgeHype FR raid list (based on Wowhead) | 2026-11-25 | A | B | A |

### Cited Findings
- **Wowhead tier list** (updated 2026/12/09, patch 1.60.1, author Riyani, rating 2.1/5 from 53 votes): page metadata confirmed this session, but the body did not render (CloudFront 403 in Playwright; WebFetch returned boilerplate). Verdicts and quotes per the baseline:
  - Frost: "currently the weakest of the Mage specs".
  - Arcane: "the best burst out of any Mage spec… competitive in longer encounters".
  - Source: [Wowhead tier list](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings)
- **Wowhead spec guides:**
  - Arcane overview, updated 2026-12-05, author Foolipe.
  - Frost overview, updated **2026-11-18** (author Porom), so it predates the Dec 1 fixes and the T1 rework.
  - Wowhead's best Arcane build heading: "BEST ARCANE MAGE PVE RAID AND DUNGEON BUILD" (Arcane-Fire 32/16/3).
  - Sources: [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps); [Wowhead Frost overview](https://www.wowhead.com/forever/guide/classes/mage/frost/overview-pve-dps); [Wowhead Arcane talents](https://www.wowhead.com/forever/guide/classes/mage/arcane/talent-builds-pve-dps)
- **Forever Meta** (averages 6 sources; read 2026-12-12):
  - Arcane PvE A, 70/100: ConquestCapped B, Icy Veins A, MythicSim B, KaidGames A, PGW A, The Comeback Kids B.
  - Frost PvE B, 50/100: ConquestCapped C, Icy Veins C, MythicSim C, KaidGames B, PGW B, The Comeback Kids B.
  - In PvP both are S.
  - Sources: [Arcane](https://forevermeta.gg/spec/arcane-mage/); [Frost](https://forevermeta.gg/spec/frost-mage/)
- **wowforevertierlist.com** (updated 2026-12-08, written before raids opened):
  - Raid: Fire A, Arcane B ("Arcane Blast's mana cost climbs with every stack"), Frost C ("its strengths, control and safety, do little against a raid boss… Ice Lance and Fingers of Frost add damage against frozen targets, which bosses usually are not").
  - Dungeons: all three B. "Arcane Explosion gives Mages their best damage on packs but also pulls threat." Frost: "Pick it for control rather than for the damage meter."
  - Sources: [mage page](https://wowforevertierlist.com/classes/mage); [raid tier list](https://wowforevertierlist.com/tier-list/raids). The old URL /classes/mage/raid now returns 404.
- **JudgeHype raid tier list** (updated 25/11/2026; source "Wowhead"): Mage Feu tier A, Mage Arcanes tier A, Mage Givre tier B. No spec-specific reasoning. — [JudgeHype](https://wowforever.judgehype.com/article/tier-list-dps-tank-et-soigneurs-raids-wow-forever/)
- **JudgeHype Frost guide** (updated 04/12/2026): raid build 18/0/33 "conserve Froid hivernal". No verdict versus the other specs. — [JudgeHype Frost guide](https://wowforever.judgehype.com/article/guide-mage-givre-wow-forever/)

### Inferences
- The two "Frost = C" raid lists (Wowhead, wowforevertierlist) predate meaningful logs. The Dec 10–12 logs (Frost 19th–20th of 20) confirm them rather than overturn them.

### Gaps
- Icy Veins and Method Forever mage pages were not opened directly; their grades come via Forever Meta only.
- Wowhead's text is not re-verified after Dec 10 (blocked).

## 6. Creator verdicts (dated), Arcane vs Frost for raid and dungeons

### Takeaway
No creator found argues that Frost out-damages Arcane in raids. Sim-driven creators (PGW, Liljaina, Forever Codex, ConquestCapped) rank Arcane or a Fire hybrid above Frost. Streamers (Xaryu, Venruki) made Arcane/Arcane-Fire content for raid week. **Spoken verdicts could not be verified**: YouTube caption tracks returned empty to the headless browser.

### Cited Findings
- **Perfect Gaming Weather:**
  - Dec 8 list: Frost last of 20, Arcane 15th, Fire 16th (Section 2). — [video](https://www.youtube.com/watch?v=JUKOd3LED88)
  - Dec 10 "Every Mage Build Simmed": verdict not readable. — [video](https://www.youtube.com/watch?v=-8YdMMzZWHo)
- **Xaryu:**
  - "Which Mage Spec Should I ACTUALLY Play in WoW Forever?", published **2026-12-01**. Chapters: "Weekend Theorycrafting", "Fire vs Arcane Hybrid Builds", "Synergies and Frost in PvE", "Pure Arcane vs Frostfire", "Sim Results by Spec". — [video](https://www.youtube.com/watch?v=E8KOkmoZzSU)
  - "How to ACTUALLY Play Arcane Mage in WoW Forever", published **2026-12-10** (raid day 1). — [video](https://www.youtube.com/watch?v=jqhnliGfE8w)
  - Both descriptions are boilerplate, so his spoken verdict is unverified.
- **HitCapped, "Did Blizzard Ruin Mage in WoW: Forever?"** (2026-12-10):
  - No raid data yet: "every boss ranking in it comes from simulations".
  - Chapter "Which Spec Fits You".
  - "Blizzard has said that more class tuning is coming as more players reach 60."
  - Source: [video](https://www.youtube.com/watch?v=bc6akdsunL4)
- **Liljaina, "Which Mage Spec Does the Most DPS in WoW Forever?"** (2026-11-30):
  - Recommends "the Mage Raid Build: 16 Arcane, 32 Fire, 3 Frost", described as the "Mage Raid Build, Highest Single Target DPS (16/32/3)". "Simmed on WoWSims for Forever."
  - ~600 DPS on Instructor Malicia in budget pre-raid gear.
  - She treats a Fire-main hybrid, not Frost, as the top single-target build.
  - Source: [video](https://www.youtube.com/watch?v=ATX7INrDnSk)
- **Forever Codex** (Dec 5–7): "Arcane Keeps the Set" (T0.5) and Int weights favouring Arcane. — [video](https://www.youtube.com/watch?v=uCKEia-lFRY) (per the baseline)
- **Ballasta (FR, 2026-11-26):** 32/16/3 Arcane is the best level-60 PvE DPS build. — [video](https://www.youtube.com/watch?v=CxJchkRgvrY) (per the baseline)
- **Le Gobelin Malin (FR, ≈2026-11-28):** "Arcanes, Feu ou Givre ? La bonne spé pour l'XP, les raids et le PvP". Verdict not readable. — [video](https://www.youtube.com/watch?v=JmIitK277IA) (per the baseline)
- **Venruki:** "I Made A Glass Cannon Build For Arcane Mage" (≈Nov 27) and "Prepare For… First Raid As A Mage (NO TIER 0.5)" (Dec 7). Spoken spec choice unverified. — [video 1](https://www.youtube.com/watch?v=hQqGnMic3zI); [video 2](https://www.youtube.com/watch?v=F_AIX2o4AIQ) (per the baseline)
- **Pro-Frost dissent:** iektan, "FROST MAGE IN ENDGAME IS CRAZY STRONG! … (NEW META)" (≈Nov 20). It predates the Dec 1 fixes, the T1 rework and raid logs. — [video](https://www.youtube.com/watch?v=ofWjqjBVF04) (per the baseline)

### Inferences
- The opinion consensus is: **Arcane (or Arcane-Fire) for raid and dungeon damage, Frost for leveling, PvP and safety.** No dated, post-Dec-1 creator source argues Frost is better for raid damage.

### Gaps
- Transcripts for all of these videos were blocked: `captionTracks` existed, but the timedtext requests returned 0 bytes.
- Xaryu's, PGW's, Venruki's and Le Gobelin Malin's actual spoken conclusions remain unknown.
- No Reddit thread comparing Arcane vs Frost raid performance was found by search.

## 7. Practical factors: ease, movement, threat, utility, Winter's Chill, mana, raid-leader preference

### Takeaway
In Forever, **Frost brings no raid-wide debuff**: Winter's Chill was reworked into a personal stack that empowers your own Cone of Cold. So the old "bring a Frost mage for Winter's Chill" argument is gone.

**Frost's practical edges:**
- Survivability (Ice Block at 16 points, 5-minute cooldown; Ice Barrier).
- Control and safety in dungeons.
- Simpler mana.

**Arcane's practical edges:**
- Burst (Arcane Power, every 2 min with T1 5-piece).
- The best pack damage in the game.
- Easy target swaps (no debuff upkeep).

**Arcane's costs:** threat on packs and mana on long fights.

### Cited Findings
- Winter's Chill: "no longer adds crit: Frostbolt and Ice Lances empowered by Fingers of Frost stack it, and each stack adds 20% to your next Cone of Cold plus 7% of your spell damage (datamined)". Frost should take it "only if you plan around Cone of Cold". — [wowforevertierlist mage](https://wowforevertierlist.com/classes/mage)
- Ignite, Improved Scorch and Winter's Chill benefit only the applying mage (Oct 7 "class deep dive"). — [classicwowforever.com class changes](https://classicwowforever.com/class-changes/mage/) (per the baseline)
- JudgeHype: "À cinq charges de Froid hivernal, utilisez Cône de froid lorsque vous êtes à portée". Frost must step into Cone of Cold range (melee-ish) to cash in its stacks. — [JudgeHype Frost guide](https://wowforever.judgehype.com/article/guide-mage-givre-wow-forever/)
- Raid buff/debuff landscape:
  - Raid-wide magic-damage debuff: Curse of the Elements (up to +10%), a Warlock asset.
  - Improved Shadow Bolt and Shadow Weaving are now personal.
  - In 10/20-player raids, "a spec that brings nothing but its own damage has to out-damage a hybrid".
  - Source: [wowforevertierlist raid tier list](https://wowforevertierlist.com/tier-list/raids)
- Arcane in dungeons: Arcane Explosion is the best pack damage but pulls threat, and Arcane Blast's climbing cost makes long runs hard. — [wowforevertierlist mage](https://wowforevertierlist.com/classes/mage)
- Arcane leads all specs on 5 targets in MythicSim. — [ConquestCapped](https://conquestcapped.com/guides/wow-forever/dps-sims/)
- Frost: Ice Block is a 16-point talent with a 5-minute cooldown. Fire and Arcane "have no emergency button at all". — [wowforevertierlist mage](https://wowforevertierlist.com/classes/mage)
- Frost weakness: "Les résistances et immunités au Givre limitent l'intérêt de nombreux talents". — [JudgeHype Frost guide](https://wowforever.judgehype.com/article/guide-mage-givre-wow-forever/)
- Fire's Improved Scorch upkeep makes target swapping costly; Arcane doesn't need it. — [Wowhead tier list](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings) (per the baseline)
- Possible Frost bug: Bodhi Plays (≈Dec 6), "Fingers of Frost + Ice Lance Bug? (No Bonus Damage)". Unverified, and no Blizzard fix has been posted. — [video](https://www.youtube.com/watch?v=4_tgC7JEwIg) (per the baseline)

### Inferences
- **What raid leaders want:** no source explicitly states this. With small raids (5–6 DPS slots in a 10-player raid) and no Winter's Chill raid debuff, the decision rests on damage, and logs favour Arcane by ~30%. Frost's only raid selling points are personal survival and slows/roots for adds, which few bosses need.
- **Arcane mana risk:** worst on long bosses and with weak healers/long progression wipes. Use rank-1 Fireball filler, Major Mana Potions and Evocation. The Dec 11 Greater Arcane Elixir price cut lowers consumable costs.
- **Frost's realistic role:** a farming/PvP/leveling and safe-dungeon second spec, as the user already uses it.

### Gaps
- No raid-leader or guild-recruitment statement on mage spec preference was found.
- No source quantifies Arcane threat in raids (Arcane Subtlety reduces it); this matters mainly in dungeons.
