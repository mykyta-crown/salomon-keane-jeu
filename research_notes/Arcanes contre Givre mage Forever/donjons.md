# Mage specs in 5-player dungeons, WoW: Forever (Arcane / Arcane-Fire vs Frost vs Fire), as of 2026-12-12

Scope: WoW: Forever (patch 1.60.x, level 60) only. All web data was read on 2026-12-12 unless stated otherwise. **[MEASURED]** marks log data. **[OPINION]** marks tier lists, guides and creators. Baseline (not redone): `research_notes/Guide mage WoW Forever/02_specs_logs_rotation.md` and `01_jeu_phase_hotfix.md`.

## 1. Forever Logs dungeon statistics: per-spec mage DPS on dungeon bosses

### Takeaway
**[MEASURED]** Forever Logs does have dungeon data. On the Statistics page, open the content toggle "Raids", switch it to "Dungeons", then pick a dungeon or "All Dungeons". The URL looks like `https://foreverlogs.gg/statistics?phase=2&location=Scholomance`.

On the level-60 dungeons the user runs (UBRS, LBRS, Scholomance, Stratholme), **Arcane is the best mage spec on bosses by about +25-40% average DPS over Frost**. The only exception is LBRS, where Arcane and Frost are about equal. Fire is usually last, with very small samples.

At the user's gear level (ilvl 54-59), Arcane's median boss parse is about **+54% over Frost** (470 vs 306 DPS). These numbers cover **boss encounters only**, which last about 20-40 s. They do not measure trash or AoE pack damage.

### Cited Findings
**Statistics page, "All Dungeons"** ([foreverlogs.gg/statistics?phase=2&location=All+Dungeons](https://foreverlogs.gg/statistics?phase=2&location=All+Dungeons)). Filters: "All Bosses / Entire Phase / All Percentiles / All Targets (Boss + Adds)". Values are Avg / Median / P25 / P75 / P95 / Max / Min DPS. Rank is the position on the chart, which is sorted by average, out of 30 specs. **[MEASURED]**
- Arcane: 355 / 366 / 187 / 496 / 685 / 1,428 / 2. Rank **4th of 30**. Only Elemental Shaman (458), Destruction Warlock (393) and Assassination Rogue (392) are ahead.
- Frost: 284 / 277 / 111 / 411 / 591 / 1,229 / 7. Rank 14th.
- Fire: 208 / 111 / 55 / 345 / 539 / 1,042 / 16. Rank 17th.
- "All Dungeons" includes leveling dungeons (RFC, Deadmines, the new low-level dungeons…). Their low-level parses pull every average down. Frost is the most played leveling spec, so this probably penalises Frost more. The per-dungeon numbers below are the better comparison.

**Sample sizes.** The Rankings page with `class=Mage&spec=X` ([example](https://foreverlogs.gg/rankings/damage/all-bosses?phase=2&location=All+Dungeons&class=Mage&spec=Arcane)) shows "Showing 100 of N". **[MEASURED]**
- Dungeon boss parses (all dungeons): **Arcane 520, Frost 668, Fire 103**. That is 1,289 mage parses out of 13,101 dungeon parses in total.
- So Frost has more parses than Arcane but lower DPS.

**Per dungeon, statistics page (Avg / Median / P95 / Max; rank among all specs on that dungeon's chart)** **[MEASURED]**

| Dungeon | Arcane | Frost | Fire | Arcane vs Frost (avg) |
|---|---|---|---|---|
| Upper Blackrock Spire | 473 / 457 / 768 / 1,060 (**2nd of 30**) | 381 / 377 / 611 / 718 (18th) | 375 / 383 / 557 / 573 (15th) | **+24%** |
| Lower Blackrock Spire | 423 / 423 / 599 / 685 (8th of 28) | 430 / 382 / 999 / 1,229 (7th) | 584 / 361 / 1,042 / 1,042 (1st; tiny n) | −2% (Frost avg inflated by one player, see below) |
| Scholomance | 460 / 465 / 642 / 1,428 (6th of 28) | 329 / 331 / 541 / 699 (15th) | 258 / 255 / 382 / 382 (20th; 1 player) | **+40%** |
| Stratholme – Living | 366 / 346 / 683 / 737 (11th of 27) | 292 / 275 / 525 / 629 (15th) | no data | **+25%** |
| Stratholme – Undead | 403 / 414 / 643 / 654 (6th of 30) | 316 / 295 / 507 / 599 (20th) | 369 / 349 / 508 / 508 (19th) | **+28%** |
| Dire Maul – North | 449 / 408 / 864 / 864 | 358 / 342 / 539 / 637 | – | +25% |
| Dire Maul – West | 436 / 458 / 512 / 512 | 328 / 313 / 487 / 487 | – | +33% |
| Dire Maul – East | 400 / 420 / 479 / 479 | 302 / 276 / 527 / 527 | 490 / 404 / 778 / 778 | +32% |
| Blackrock Depths | 325 / 271 / 772 / 780 | 403 / 361 / 784 / 792 | – | −19% (BRD includes many sub-60 players) |

— [foreverlogs.gg/statistics](https://foreverlogs.gg/statistics?phase=2&location=Upper+Blackrock+Spire) (change `location=` per dungeon), read 2026-12-12

**Parse-level extraction by ilvl.** Taken from the per-dungeon Rankings pages filtered to Mage plus spec. These list each boss with player, ilvl, DPS, date and duration. I pooled UBRS, LBRS, Scholomance and both Stratholme wings. **[MEASURED]**
- **Arcane:** n = 255 boss parses, 46 players. Median **463** DPS. At ilvl 54-59: n = 85, median **470**. Parses dated after Dec 1 (post-hotfix): n = 126, median 496.
- **Frost:** n = 237, 37 players. Median **355**. At ilvl 54-59: n = 59, median **306**. Post-Dec 1: n = 79, median 346.
- **Fire:** n = 45, 10 players. Median 341. At ilvl 54-59: n = 16, median 260.
- Per dungeon at ilvl 54-59, median Arcane vs Frost:

  | Dungeon | Arcane | Frost | Arcane lead |
  |---|---|---|---|
  | UBRS | 634 (n 11) | 590 (n 8) | +7% |
  | LBRS | 450 (n 17) | 267 (n 17) | +69% |
  | Scholomance | 440 (n 29) | 296 (n 11) | +49% |
  | Strat-Living | 385 (n 13) | 306 (n 13) | +26% |
  | Strat-Undead | 468 (n 15) | 279 (n 10) | +68% |

- Typical boss duration is short. The median parse length per dungeon is 20-41 s. For example, Scholomance has a median of 34 s for Arcane and 41 s for Frost. Durations are also visible on the top-100 board, for example "Lorekeeper Polkelt 1,403 DPS, 53s".
- Kills per boss are visible: for example, "Lorekeeper Polkelt – Kills: 36" and "Rattlegore – Kills: 36" in the Scholomance Arcane view.

— [Forever Logs rankings, Scholomance Arcane example](https://foreverlogs.gg/rankings/damage/all-bosses?phase=2&location=Scholomance&class=Mage&spec=Arcane) (same pattern for the other dungeons and specs), read 2026-12-12

**Top-100 dungeon DPS board, all classes** ([foreverlogs.gg/rankings/damage/all-bosses?phase=2&location=All+Dungeons](https://foreverlogs.gg/rankings/damage/all-bosses?phase=2&location=All+Dungeons)) **[MEASURED]**
- There are 13 mage entries: **8 Arcane, 4 Frost, 1 Fire**.
- Arcane: #3 Gangsta, Lorekeeper Polkelt, 1,403 DPS, ilvl 62, 2026-12-07, 53 s. #13 Shogi, Solakar Flamewreath, 1,060, 2026-12-02. Others at #59, 67, 71, 79, 88 and 95, with 803-864 DPS on UBRS/DM-N bosses.
- Frost: #7 and #8 by Toma (Naga Rave Cave), 1,229 on Halycon and 1,135 on Omokk, ilvl 62, Nov 19-20. These are **pre-Dec-1-hotfix** parses. Also #19 Star, Halycon, 1,008, Dec 2, and #20 Disco, Halycon, 999, Dec 11. All Frost entries are LBRS pack/add bosses (Halycon, Omokk).
- Fire: #15 Little, Shadow Hunter Vosh'gajin, 1,042, Dec 5.
- The board is led by Elemental Shaman "Diablow" (2,344 DPS on a 2-second Mutanus parse).

**Access notes**
- The `phase=1` URL silently shows the same data as phase 2. Dungeon parses date from Nov 16 onward, so "Phase 2" on this site covers dungeon logs since launch, not only since raids opened.
- The Statistics page does not show per-spec n. The counts above come from the Rankings "of N" text.
- I used only publicly rendered pages (headless Chromium). I sent no direct API calls (the site's API is closed to direct access) and spoofed no headers.

### Inferences
- **The Arcane lead on dungeon bosses is consistent and large**: +24% to +40% average DPS in UBRS, Scholomance and Stratholme, and about +50% median at ilvl 54-59. It is not driven by one player. Arcane has 46 distinct players in the pooled set, and the result holds after excluding the top Frost player (Frost median without "Toma" drops from 355 to 329).
- Short boss fights (20-40 s) favour Arcane's burst: Arcane Power, Arcane Blast stacks and Arcane Wrath. They also hide Arcane's main weakness, mana over long fights. In dungeons, mana resets between pulls with drinking, so Arcane's mana problem matters much less than in raids.
- Frost's best dungeon results are on **multi-target bosses with adds** (LBRS Halycon with her whelps, Omokk with his ogres). There, Blizzard, Cone of Cold and Shatter let Frost match or beat Arcane. This is the closest log proxy for "AoE pack" performance.
- Fire is marginal in dungeons: n = 103, low medians, and Improved Scorch ramp-up is wasted on 20-40 s bosses.
- **The logs measure boss damage only. Trash/AoE pack damage, which is most dungeon time, is not measured anywhere I found.**

### Gaps
- Per-bracket breakdowns ("Top 10% / Top 25%…") and per-boss spec splits were not extracted.
- The per-dungeon rankings tables may show only the top entries per boss, which biases medians upward. The bias applies equally to all specs.
- Forever Logs' rule for labelling spec (most talent points?) is not documented. An 18/0/33 build counts as "Frost" and a 32/16/3 as "Arcane" under that assumption, which is unverified.
- No trash-pull DPS, full-run DPS or "time to clear" data exists on Forever Logs (encounters are bosses only).

## 2. Tier lists for dungeons specifically

### Takeaway
**[OPINION]** No tier list gives a clear dungeon winner among mage specs:
- **wowforevertierlist.com** (updated 2026-12-08) rates **Arcane B, Fire B, Frost B** for dungeons. It calls Arcane "best damage on packs" (with threat), and Frost "control rather than damage".
- **forevermeta.gg** (refreshed 2026-12-12) has no dungeon column. Its PvE consensus is **Arcane A, Fire A, Frost B**, and some of its sources call Arcane "great in dungeons".
- **Wowhead** (DPS tier list 2026-12-09, from baseline) has Fire A, Arcane A, Frost C, and labels the Arcane Fire build "PvE raid and dungeon build".

Taken together, these and the logs make Arcane the best dungeon DPS and Frost the control/safety pick.

### Cited Findings
- **wowforevertierlist.com, dungeon tier list.** "Updated December 8, 2026" (hotfixes through Dec 7).
  - Method: 28 specs ranked within role. The factors in order are tank threat on packs, healer support, damage on packs, and group utility. Based on expert judgment from beta testing to level 30 plus later Blizzard changes. The page itself says there are **no logs or statistics** behind the ranking.
  - S tier: Protection Paladin, Holy Priest, Fury Warrior. Ranged A tier: the three Warlock specs.
  - Mage: Arcane **B**: "Arcane Explosion gives Mages their best damage on packs but also pulls threat", and Arcane Blast's rising cost makes long runs hard.
  - Fire **B**: Heating Up/Combustion "pay off more on long single-target fights than on trash".
  - Frost **B**: Blizzard's area slows were weakened against bots, "so the old Frost pack pull is much weaker". Pick it for control, not damage.
  — [wowforevertierlist.com/tier-list/dungeons](https://wowforevertierlist.com/tier-list/dungeons); [wowforevertierlist.com/classes/mage](https://wowforevertierlist.com/classes/mage)
- **Same site, mage class page** (Dec 8, 2026): Raids Arcane B / Fire A / Frost C; Dungeons B / B / B; PvP C / B / B; Mage farming B; Mage leveling A. — [wowforevertierlist.com/classes/mage](https://wowforevertierlist.com/classes/mage)
- **Same site, mage dungeon page** (Dec 8, 2026):
  - Arcane gives "The highest dungeon damage in Warcraft Tavern's testing".
  - "Arcane Explosion spam gives the highest damage and the highest threat."
  - Frost is "The safest spec, with strong control in dungeons."
  - Fire is weak before level 30.
  - The page warns that its builds and numbers mostly come from beta testing capped at level 30.
  — [wowforevertierlist.com/classes/mage/dungeons](https://wowforevertierlist.com/classes/mage/dungeons)
- **forevermeta.gg** (data refreshed 2026-12-12; "checked every 6 hours"):
  - PvE consensus: Arcane **A** (70/100), Fire **A** (73), Frost **B** (50).
  - Leveling: Frost S, Arcane A. PvP: Arcane S, Frost S.
  - **There is no dungeon-specific grade.** ConquestCapped's grade is labelled "Dungeons & Raids": Arcane B and Frost C (Dec 10, 2026).
  - Quoted sources: The Comeback Kids (Nov 15) on Arcane, "Top of B: great in dungeons, weaker identity for raids". Perfect Gaming Weather (Nov 15) on Arcane, "A on every boss run, B on multi-target runs". KaidGames (Nov 15) on Arcane, "Best mage burst and clean target swapping".
  — [forevermeta.gg](https://forevermeta.gg/); [forevermeta.gg/spec/arcane-mage](https://forevermeta.gg/spec/arcane-mage/); [forevermeta.gg/spec/frost-mage](https://forevermeta.gg/spec/frost-mage/)
- forevermeta also shows "Warcraft Logs" raid medians in the tens of thousands of DPS: Arcane 82,680 DPS (#10 of 20), Frost 63,518 (#19 of 20). These figures do not match Forever Logs' scale (~500 DPS). The earlier baseline also found no Forever partition on Warcraft Logs. **Treat these numbers as unverified or dubious**; only the relative ordering (Arcane far above Frost) agrees with Forever Logs. — [forevermeta.gg/spec/frost-mage](https://forevermeta.gg/spec/frost-mage/)
- Wowhead's tier list and its "BEST ARCANE MAGE PVE RAID AND DUNGEON BUILD" label for Arcane Fire 32/16/3 are in the baseline. — [Wowhead DPS tier list (2026-12-09)](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings); [Wowhead Arcane talents](https://www.wowhead.com/forever/guide/classes/mage/arcane/talent-builds-pve-dps)
- JudgeHype's Frost guide (build table updated 2026-12-04, per baseline): Frost "Raid, donjon, farm" **18/0/33** and "Donjon axé gel" (freeze-focused dungeon) **0/3/48**. Its dungeon variant takes Improved Cone of Cold, Frostbite, Improved Blizzard and Improved Frost Nova. It notes: "Les dégâts de Blizzard et les procs peuvent désormais briser Nova de givre" ("Blizzard damage and procs can now break Frost Nova"). — [JudgeHype Frost guide](https://wowforever.judgehype.com/article/guide-mage-givre-wow-forever/)

### Inferences
- Dungeon tier lists put all three specs in the same B tier because they rank by role and weight utility. Within the mage, the text of every source puts Arcane on top for damage and Frost on top for safety/control. The logs (§1) confirm the damage half.

### Gaps
- I found no dungeon-specific tier list built from logs. forevermeta has no dungeon column.
- wow.gg/meta/forever was not re-read (baseline snippet: Arcane above Fire C and Frost D).

## 3. AoE, the Dec 1 "Mage AoE got NERFED" hotfix, mana sustain and control

### Takeaway
The Dec 1, 2026 official hotfix had **no direct damage change to Arcane Explosion, Flamestrike or Cone of Cold**. What creators called "Mage AOE got NERFED" (Berke, 2026-12-02) is the set of bug fixes listed below. They mostly hit **Frost's Blizzard-based AoE** (Fingers of Frost procs) and the **Clearcasting/mana economy of Blizzard**. Arcane Explosion is untouched.

Together with the earlier slow nerfs (Improved Blizzard 40% instead of 65%; Cone of Cold changes) and a design goal that "one Mage should not be able to kill around 20 mobs at once", Frost's pack-farming identity is weaker. Arcane Explosion with Arcane Subtlety is now the strongest grouped-pack tool, limited by threat and mana.

### Cited Findings
**The Dec 1, 2026 hotfix (mage parts)** — [Blizzard hotfixes page 24315281](http://worldofwarcraft.blizzard.com/en-us/news/24315281/wow-forever-hotfixes-december-9-2026); [MMO-Champion](https://www.mmo-champion.com/content/14738-WoW-Forever-Hotfixes-December-1-2026); [forevermeta Arcane changes](https://forevermeta.gg/spec/arcane-mage/)
- Frost: "Fingers of Frost no longer rolls 1 time for every target struck by an Area of Effect. It now rolls 1 time per wave of Blizzard."
- "Fixed an issue where Blizzard was still rolling for Clearcasting activations at lower ranks and rolling twice on max rank." This means fewer free Blizzards, so less mana for AoE.
- "Fixed an issue where Frostfire Bolt was gaining two times the normal benefit from Arcane Blast stacks."
- Fire: the second of two back-to-back Pyroblasts no longer keeps Heating Up stacks.
- PvP: "Frigid Power is now categorized as Magic and can be dispelled."
- Same day, general changes (per wowforevertierlist): **dungeon enemies level 50+ deal 10% more damage**, and **drinks restore 25% more mana**. — [wowforevertierlist.com/classes/mage/dungeons](https://wowforevertierlist.com/classes/mage/dungeons); drinks +25% also in baseline `01_jeu_phase_hotfix.md` (Blizzard 24315281)

**Creator framing** (titles only; transcripts were not accessible, and YouTube pages render no description to WebFetch):
- Berke, "Mage AOE got NERFED - Wow Forever." (2026-12-02).
- WoW Forever Insider, "Blizzard Just Nerfed Mage AoE Again in WoW Forever" (≈12-03) and "WoW Forever Mage AoE After the Dec 1 Nerfs: What Works Now" (≈12-04).
- The Forever Brief, "Did Frost Mage AoE Get NERFED?" (≈12-03).
— [Berke](https://www.youtube.com/watch?v=Cx9qdCX0mJg); [Insider 1](https://www.youtube.com/watch?v=eArSErtKTr0); [Insider 2](https://www.youtube.com/watch?v=TN9-kaw05CA); [Forever Brief](https://www.youtube.com/watch?v=hduI7Q5-oA4) (list from baseline `03_youtube_transcriptions.md`)

**Other AoE-related changes, by date**
- Nov 25: Revelation weapon enchant no longer rolls per target hit by AoE, and no longer covers the whole channel. It "rolls once per Blizzard wave and crits only that wave". — [baseline 03 (Blizzard hotfixes)](https://worldofwarcraft.blizzard.com/news/24315281); [ConquestCapped AoE farming (updated 2026-12-07)](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)
- Nov 13: Frost Nova is now broken by proc damage and Blizzard damage. This hurts the Nova + Blizzard combo. — [forevermeta Frost](https://forevermeta.gg/spec/frost-mage/)
- Nov 9: Flamestrike ground ticks no longer consume Clearcasting. Arcane Concentration chance is now split across cast and bolts. — [forevermeta Arcane](https://forevermeta.gg/spec/arcane-mage/)
- Nov 3 (launch build): Ice Lance has an 8 s cooldown shared with Fire Blast, with a +300% bonus on frozen targets. Winter's Chill is 20% per stack, used to empower Cone of Cold. Ice Barrier gives +15% Frost damage for 1 min (+5% more while the shield holds). — [forevermeta Frost](https://forevermeta.gg/spec/frost-mage/)
- **Dec 11: Ice Barrier ranks 1-2 +20%, rank 3 +10%. Mana Shield and Fire/Frost Ward base points raised.** This is a small survivability buff, not a damage change. Mage was "untouched in the Dec 12 hotfixes". — [forevermeta Frost](https://forevermeta.gg/spec/frost-mage/); [forevermeta.gg](https://forevermeta.gg/)

**Slows, target caps and design intent**
- Improved Blizzard: "Without Permafrost the slow is 40% for 1.5 seconds". With Permafrost: 50% for 2 s. In Classic it was up to 65%.
- Cone of Cold: "slows by 40% for 6 sec, plus 10% and 3 sec on the first 4 targets". Up to 60% on 4 targets with Permafrost.
- "Blizzard has not announced a target cap for Blizzard or Arcane Explosion."
- Lower Blizzard ranks no longer trigger Clearcasting: "rank 1 is for the slow and max rank for damage".
- Procs (Arcane Concentration, Frostbite, Fingers of Frost) "trigger less often from a rank learned more than 12 levels below you".
— [ConquestCapped Mage AoE farming (pub. 2026-11-26, upd. 2026-12-07)](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)
- Blizzard's statement: "tanks will only hold three to four targets", so whole-room pulls are gone. Players dispute whether a hard target cap exists. Developer aim: "one Mage should not be able to kill around 20 mobs at once". — [wowforevertierlist.com/classes/mage/dungeons](https://wowforevertierlist.com/classes/mage/dungeons) (Dec 8; cites Blizzard dev notes Sep–Oct 2026)
- Warcraft Tavern's AoE guide (undated): "Frost took the biggest hit in AoE due to the slow reduction", and "massive nerfs to Permafrost, Improved Blizzard, and Cone of Cold". Arcane: "Unlike the other specializations, you'll get to use Arcane Concentration all throughout". Fire: "The only issue with Fire Mage AoE farming is the mana consumption." Arcane uses Blizzard only "in dungeons when close range is unsafe". — [Warcraft Tavern Mage AoE guide](https://www.warcrafttavern.com/forever/guides/mage-aoe/)

**Threat and mana in dungeons**
- Arcane Subtlety, Burning Soul and Frost Channeling each cut threat by up to 30%. Start AoE only after the tank has its targets. Keep Frost Nova ready and step back toward the tank. — [wowforevertierlist.com/classes/mage/dungeons](https://wowforevertierlist.com/classes/mage/dungeons)
- Wowhead (Foolipe), on Arcane: "While doing dungeons, the AoE feels amazing and is by far the highlight of the specialization, with high threat reduction from Arcane Subtlety, allowing you to use Arcane Explosion as much as you want". — [Wowhead Arcane overview](https://www.wowhead.com/forever/guide/classes/mage/arcane/overview-pve-dps) (baseline)
- Mana sustain:
  - Mage Armor keeps 50% regen while casting (30% in Classic), and Arcane Meditation also gives 50% (baseline: Wowhead stat page).
  - A forum analysis says dungeons are hard on mana unless you wand, but wands no longer scale with spell power and fire only after 0.5 s standing still (since Oct 15).
  - Conjured water matters more since drinks give +25% (Dec 1).
  — [wowforevertierlist.com/classes/mage/dungeons](https://wowforevertierlist.com/classes/mage/dungeons)
- Arcane Blast's cost rises by 100% per stack, which makes long runs hard for Arcane (wowforevertierlist). The Warcraft Tavern Arcane guide says Arcane is "very reliant on Clearcasting procs to keep your MP healthy". — [Warcraft Tavern Arcane guide](https://www.warcrafttavern.com/forever/guides/arcane-mage/)
- For Frost AoE farming, ConquestCapped calls mana "the limit on every pull" and treats a free Clearcasting Blizzard as "the biggest single gain". Its farm build is **18/0/33** (Imp. Blizzard 3/3, Permafrost 3/3, Frost Channeling 3/3, Arcane Concentration 5/5, Arcane Meditation 3/3, Magic Absorption 2/2, Fingers of Frost 1). The article covers solo farming only, not group dungeons. — [ConquestCapped AoE farming](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)
- Morphus TV (2026-12-10), "This New Trinket Solves Mage AoE Mana": the Darkmoon Blue Dragon card trinket plus a Revelation/Insight weapon swap (description only). — [video](https://www.youtube.com/watch?v=sQS5urRhtwg) (baseline 03)

**Survivability and control**
- Frost: Ice Block, Cold Snap and Ice Barrier "allow Frost to deal with situations the other specs can't". Frost has "effective AOE through Improved Cone of Cold, even if the days of permanently slowing and AOEing large packs of mobs with Blizzard are gone" (Wowhead tier list, Dec 9). — [Wowhead tier list](https://www.wowhead.com/forever/guide/classes/tier-lists/dps-pve-rankings) (baseline)
- Arcane "has little to no survivability compared to other Mage specializations". It cannot reliably use Mana Shield, and its emergency option is Mana Shield plus Evocation. — [Warcraft Tavern Arcane guide](https://www.warcrafttavern.com/forever/guides/arcane-mage/)
- In dungeons, control means Polymorph, Counterspell and Frost Nova. Blizzard stresses that "crowd control, Polymorph included, and threat discipline matter in WoW Forever dungeons". — [wowforevertierlist.com/classes/mage/dungeons](https://wowforevertierlist.com/classes/mage/dungeons)

### Inferences
- **Effect of Dec 1 on Arcane vs Frost:** Frost lost its Blizzard → Fingers of Frost → Ice Lance shatter-burst scaling with target count, and some free Blizzards (Clearcasting fix). Arcane Explosion was not changed. An Arcane Fire build only loses the minor Pyroblast/Heating Up double-dip. The fix therefore **widens the AoE gap in Arcane's favour** in grouped pulls.
- Post-Dec-1 log parses fit this: Arcane's pooled median rose slightly (496 post vs 463 all), while Frost's stayed flat (346 vs 355). The samples are small, and gear progression is a confound.
- With tanks holding only 3-4 mobs and pulls kept small, AoE matters less than in Classic, and **single-target and cleave on bosses and elite packs matters more**. That favours Arcane.
- Frost still wins on **safety**: Ice Block and Ice Barrier (buffed Dec 11), plus Cone of Cold and Frost Nova peel. This matters given the +10% damage of level 50+ dungeon mobs since Dec 1, in pickup groups, or when the tank is undergeared. Frost Nova now breaks on Blizzard damage, so Nova followed by Blizzard is no longer a "freeze and burn" combo.
- Mana: Arcane burns more mana per pull, but dungeons allow drinking between pulls (+25% since Dec 1), so it is manageable. Wowhead suggests one Arcane Blast followed by Missiles/Wrath, or the wand, to save mana. Frost's 18/0/33 also takes the Arcane mana talents (Arcane Concentration, Arcane Meditation), so Frost is the more comfortable spec for long chain-pulling.

### Gaps
- No exact numbers on Arcane Explosion, Blizzard or Flamestrike damage, coefficients or target caps for Forever (rank 60 values) were found in a primary source.
- Nobody publishes a quantified Arcane vs Frost trash/AoE DPS comparison (sim or log) for group dungeons. MythicSim/Perfect Gaming Weather sim one boss and 3 targets, not dungeon packs.
- The content of the "Mage AOE got NERFED" videos is unknown beyond titles: YouTube descriptions and transcripts were not retrievable (WebFetch returned only the footer).

## 4. Creator and community opinion on dungeons and farming (dated)

### Takeaway
**[OPINION]** Guides and creators broadly agree: **Arcane (or the Arcane/Fire hybrid) for group dungeon damage**, **Frost for solo AoE farming, leveling, PvP and safety**. Frost's classic "kite a whole dungeon behind Blizzard" farming is described as gone or weakened. I found no Reddit or forum threads through search; all hits were guide sites.

### Cited Findings
- **ConquestCapped** (2026-12-07): "A Frost Mage at level 60 is still one of the best solo gold farmers in WoW Forever, but the Classic trick of kiting a whole dungeon behind one Blizzard does not work here". Best farm listed: the Krol'dok ogre mega-pull. — [ConquestCapped AoE farming](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/) (quote via search snippet; article read for the build and dates)
- **Gamingcy** (date not shown): for group dungeon spam, "Arcane or Fire is fine"; Frost is recommended on PvP servers. — [gamingcy.com](https://gamingcy.com/blog/wow-forever-mage-leveling-guide) (search snippet only)
- **Skycoach** (date not shown): "Blizzard has deliberately reduced the effectiveness of mage AoE farming." Mobalytics: Blizzard's chill "nerf … will make solo AOE farming a bit more difficult". — [Skycoach](https://skycoach.gg/blog/wow-forever/articles/forever-mage-guide); [Mobalytics Frost guide](https://mobalytics.gg/wow-forever/classes/frost-mage-guide) (search snippets only)
- **The Comeback Kids** (Nov 15, 2026), on Arcane: "Top of B: great in dungeons, weaker identity for raids". **Perfect Gaming Weather** (Nov 15), on Arcane: "A on every boss run, B on multi-target runs". — [forevermeta.gg/spec/arcane-mage](https://forevermeta.gg/spec/arcane-mage/)
- Video titles from baseline `03_youtube_transcriptions.md` (transcripts not read):
  - SEANO, "The VERY BEST Mage Dungeon Builds for you Pre-BiS Farm!" (2026-11-07).
  - Palumor, "How to Max DPS as a Mage | WoW Forever Dungeon Guide" (2026-11-20).
  - Liljaina, "This build CRANKS in Dungeon AND Raids!" (≈11-29; Arcane/Fire 16/32/3, BRD run).
  - Creators broadly converge on an Arcane/Fire hybrid for PvE, with Frost "framed for PvP and AoE farming".
  — [SEANO](https://www.youtube.com/watch?v=zbVYUUCuLhQ); [Palumor](https://www.youtube.com/watch?v=VdmbSO_ZCog); [Liljaina](https://www.youtube.com/watch?v=0YGBDzM8TfY)
- Popularity, not performance: level-60 mages are Frost 53.4%, Fire 26.3%, Arcane 20.3% (PCGames.de, via baseline snippet). The Forever Logs dungeon parse counts (Frost 668 > Arcane 520 > Fire 103) match this ordering. — [PCGames.de](https://www.pcgames.de/World-of-Warcraft-Spiel-42971/News/WoW-Forever-statistics-specs-level-60-1561449/)

### Inferences
- Popularity (Frost most played) and performance (Arcane best on dungeon bosses) diverge. Many Frost players are farming or leveling specs who also run dungeons. That partly explains Frost's lower log medians, but Arcane's advantage persists inside the same ilvl band.

### Gaps
- Reddit (r/wowforever or similar) and Wowhead comments on dungeon spec choice could not be found through search. They were not fetched directly.
- No dated creator statement directly comparing Arcane and Frost **in group dungeons** with numbers was found.

## Synthesis for the user (pre-raid human, ilvl ~57, UBRS/LBRS/Scholomance/Stratholme)

These points are inferences from the sections above:
- **Boss damage:** play Arcane (Arcane Fire 32/16/3). Measured median at ilvl 54-59 is ≈470 vs ≈306 for Frost (+54%). Average across those four dungeons is +24-40%, with LBRS about equal. This is the clearest measured gap.
- **Trash/AoE packs:** Arcane Explosion (with Arcane Subtlety) is rated the best pack damage by every source that discusses it. It needs a tank that has gathered 3-4 mobs, and you will spend mana. Frost AoE (Blizzard/Cone of Cold/Shatter) is weaker since the slow nerfs and the Dec 1 Fingers of Frost fix, but it is safer. No numbers measure this situation.
- **Mana:** Arcane needs to drink more between pulls (drinks +25% since Dec 1). Frost 18/0/33 is more comfortable for chain-pulling and solo farming.
- **Survivability/control:** Frost is better: Ice Block, Ice Barrier (buffed Dec 11), Cone of Cold, Frost Nova. Choose Frost for PUGs with weak tanks, for solo farming, or as the dual-spec second spec.
- **Fire:** not recommended for dungeons. Ramp-up is wasted on 20-40 s bosses, and its sample is small with low medians.
- **Practical answer:** Arcane Fire for dungeon groups, with Frost (18/0/33) as dual spec (level 40, 50 g) for solo farming and safety.
