# Raid DPS: Arcane vs Frost vs Fire mage in WoW: Forever (Forever Logs data, 2026-12-12)

Scope: WoW: Forever only (Classic+, level 60, patch 1.60.x). The raids opened on 2026-12-09 at 23:00 UTC, so this is about 2.5 days of logs. All numbers were read on **2026-12-12, around 12:15 UTC** from foreverlogs.gg. I loaded the public pages in headless Chromium and read the JSON those pages fetch themselves. Direct calls to the API are refused ("API access not allowed", per the earlier notes), so I did not use them. I did not bypass any bot check.

Method notes that apply to every number below:
- **Phase-2 statistics.** Settings: "All Percentiles, All Targets (Boss + Adds)", board = all, difficulty = all. The JSON behind the page gives avg, median, percentiles p10–p99, max, min and **total_parses** for each spec, so sample sizes are now known. The 2026-12-10 notes had to infer them. — [Forever Logs statistics](https://foreverlogs.gg/statistics?phase=2)
- **Damage counting.** The FAQ says "No damage rules are currently in effect. Bosses without listed rules use default all-damage counting." All damage counts, including adds and cleave. This favours AoE and cleave specs on fights with adds. Trying a boss-only filter by URL changed nothing. — [Forever Logs FAQ](https://foreverlogs.gg/faq)
- **Spec labels come from spells cast, per encounter, not from talents.** The highest-priority "indicator spell" cast in the fight decides the label. For Mage the top indicators are Arcane Power (70), Combustion (70) and Ice Barrier (70). Pyroblast is only a priority-30 Fire indicator. "Spec is per encounter, not per player." — [Forever Logs FAQ](https://foreverlogs.gg/faq)
  - Consequence: an Arcane-Fire hybrid is labelled "Arcane" only if it casts Arcane Power in that fight. Otherwise its Pyroblast or Fire Blast casts can label it "Fire". I saw this happen. "Narelek" is labelled Arcane on Chillhowl and Amethrax but Fire on Khalith, in the same report (3330). "Crocer" is Arcane on Elder Tangleclaw and Fire on Khalith. — [Chillhowl rankings](https://foreverlogs.gg/rankings/damage/259867?phase=2), [Khalith rankings](https://foreverlogs.gg/rankings/damage/259902?phase=2)
- **Rank among specs** below means the position by average DPS among the 20 DPS specs. I excluded healer and tank specs: Resto, Holy, Disc, Guardian, Protection, Justicar, Gladiator.

## Q1. Mage spec DPS on Forever Logs: overall, per boss, sample sizes, rank vs other classes, new kills since 12-10

### Takeaway
As of 2026-12-12, **Arcane is clearly the best mage spec in raid logs**. Over the whole phase it does 507 avg / 490 median (n=166 parses), against Frost 412 / 381 (n=61) and Fire 440 / 439 (n=44). Mages as a class are still mid-to-low among DPS: Arcane is 13th of 20 DPS specs by average, Fire 19th and Frost **20th (last)**. Rogues and Warlocks lead (Subtlety 652 / 660). The top end is different: the best Arcane parses are among the highest in the game. Suo hit 1,181 DPS on Bandalar, #2 of all classes, and 7 of the top 20 Bandalar parses are Arcane mages.

### Cited Findings
**All raid bosses combined (Phase 2, "Entire Phase", data to 2026-12-12 ~12:15 UTC).** Total parses, all specs: 2,870. Mage parses: 271 in total (Arcane 166 = 61%, Frost 61 = 23%, Fire 44 = 16%). — [Forever Logs statistics](https://foreverlogs.gg/statistics?phase=2)

| Spec | Avg | Median | P75 | P90 | P95 | Max | Min | n parses | Rank by avg (of 20 DPS specs) |
|---|---|---|---|---|---|---|---|---|---|
| Arcane | 507 | 490 | 611 | 757 | 909 | 1,181 | 106 | 166 | 13th (15th by median) |
| Fire | 440 | 439 | 529 | 617 | 769 | 927 | 98 | 44 | 19th (18th by median) |
| Frost | 412 | 381 | 476 | 670 | 706 | 969 | 166 | 61 | 20th (20th by median) |
| *Ref.* Subtlety Rogue | 652 | 660 | 788 | – | 946 | 1,184 | – | 93 | 1st |
| *Ref.* Assassination Rogue | 603 | 608 | 727 | – | 832 | 1,006 | – | 98 | 2nd |
| *Ref.* Demonology Warlock | 565 | 493 | 638 | – | 1,048 | 1,269 | – | 30 | 3rd |
| *Ref.* Affliction Warlock | 555 | 562 | 660 | – | 812 | 1,115 | – | 223 | – |
| *Ref.* Enhancement Shaman | 554 | 525 | 670 | – | 869 | 1,189 | – | 214 | – |
| *Ref.* Shadow Priest | 512 | 503 | 589 | – | 771 | 956 | – | 123 | – |
| *Ref.* Balance Druid | 484 | 442 | 558 | – | 896 | 1,108 | – | 65 | – |

(Source for the whole table: [Forever Logs statistics](https://foreverlogs.gg/statistics?phase=2), read 2026-12-12.)

**Per boss (statistics with `&boss=<id>`, all data to 2026-12-12).** Format: avg / median / P95 / max (n). "Rank" = rank by avg among DPS specs present on that boss. Kills = successful encounters logged. Durations come from each boss's rankings page. — [statistics per boss](https://foreverlogs.gg/statistics?phase=2&boss=249790) (swap the id); [rankings per boss](https://foreverlogs.gg/rankings/damage/249790?phase=2)

| Boss (raid, size) | Kills / avg fight length | Arcane | Frost | Fire |
|---|---|---|---|---|
| Bandalar, Summit Guardian (Hyjal 20) — 249790 | 28 / 248 s | 761 / 811 / 1,150 / 1,181 (n=28), 6th of 20 | 648 / 670 / 969 / 969 (n=13), 16th | 626 / 605 / 789 / 789 (n=8), 20th |
| Ancient of Decay (Hyjal) — 250076 **(no data on 12-10)** | 14–15 / 265 s | 482 / 483 / 722 / 722 (n=17), 12th | 339 / 323 / 476 / 476 (n=4), 20th | 424 / 439 / 557 / 557 (n=7), 18th |
| Sylvestris Dusksong (Hyjal) — 257638 **NEW** | 5 / 312 s | 530 / 550 / 636 / 636 (n=7), 14th of 17 | none | 376 / 290 / 461 (n=2), 16th |
| Old Gloomlurker (Hyjal) — 250070 | 24–26 / 249 s | 504 / 514 / 615 / 655 (n=25), 7th | 348 / 371 / 436 / 436 (n=8), 20th | 381 / 390 / 501 / 501 (n=9), 19th |
| Gharalis the Abyssal (Hyjal) — 250075 | 13 / 222 s | 578 / 599 / 680 / 680 (n=11), 7th of 19 | 341 / 296 / 479 / 479 (n=6), 19th (last) | 457 / 457 / 551 / 551 (n=5), 17th |
| Anara Chillwind (Hyjal) — 249787 **NEW** | 3 / 163 s | 523 / 506 / 740 / 740 (n=4), 12th of 14 | 261 (n=1), 13th | none |
| Elder Minderel (Hyjal) — 253861 **NEW** | 1 / 413 s | 604 (n=1), 3rd of 9 | none | none |
| Tracker Stillwind (Hyjal) — 250074 **NEW** | 1 / 247 s | 714 (n=1), 4th of 9 | none | none |
| Chillhowl (Barrow Deeps 10) — 259867 | 34–38 / 249 s | 375 / 361 / 619 / 631 (n=22), 12th | 300 / 266 / 481 / 481 (n=4), 16th | 246 / 167 / 324 (n=2), 18th |
| Elder Tangleclaw (Barrow) — 259904 **NEW** | 10–11 / 270 s | 410 / 417 / 563 / 563 (n=6), 13th of 17 | 345 / 351 / 381 (n=3), 16th | 427 / 291 / 563 (n=2), 12th |
| Khalith the Dreadspinner (Barrow) — 259902 | 16–17 / 244 s | 423 / 436 / 577 / 577 (n=6), 9th of 18 | 307 / 306 / 308 (n=2), 18th (last) | 354 / 285 / 569 (n=4), 13th |
| Well of Sorrow (Barrow) — 259866 **NEW** | 6–7 / 210 s | 675 (n=1), 13th of 15 | 467 / 412 / 521 (n=2), 15th (last) | 697 / 467 / 927 (n=2), 12th |
| Amethrax (Barrow) — 259907 | 18 / 252 s | 490 / 488 / 639 / 639 (n=10), 10th of 18 | 357 / 348 / 439 (n=3), 16th | 323 (n=1), 18th |
| Onyxia (Onyxia's Lair 40) — 10184 | 12 / **778 s** | 358 / 332 / 563 / 729 (n=27), 12th of 19 | **360 / 377** / 466 / 466 (n=15), **11th** | 221 / 98 / 343 (n=2), 19th |

- **Progress.** The raid has 22 bosses: Hyjal Summit 13, Barrow Deeps 8, Onyxia 1. 14 of them had kills by 2026-12-12. Boss kill counts from the statistics boss list: Chillhowl 38, Bandalar 31, Old Gloomlurker 26, Amethrax 18, Khalith 17, Ancient of Decay 15, Gharalis 13, Onyxia 12, Elder Tangleclaw 11, Well of Sorrow 7, Sylvestris 5, Anara 3, Elder Minderel 1, Tracker Stillwind 1. Unkilled: Time-Lost Battalion, Kathris the Haunted, Council of Thorns, Nythus the Dreambound, The Wild King (Hyjal); Del'lynar Songwood, Ravus and Darlissa, Sonya Darkhallow (Barrow). — [statistics](https://foreverlogs.gg/statistics?phase=2); [all-bosses rankings](https://foreverlogs.gg/rankings/damage/all-bosses)
- **Guild progress on 2026-12-12.** Holy Crit Forever 4/22, rePlay Whoop 3/22, Kränkt 3/22, others ≤2/22. On 12-10 the best was Kränkt at 3/22. — [foreverlogs.gg/home](https://foreverlogs.gg/home)
- **New bosses killed since 12-10:** Sylvestris Dusksong, Anara Chillwind, Elder Minderel, Tracker Stillwind (Hyjal); Elder Tangleclaw, Well of Sorrow (Barrow Deeps). Ancient of Decay now has data (it had none on 12-10). — [statistics](https://foreverlogs.gg/statistics?phase=2)
- **Top-100 per boss.** Across the 14 killed bosses' damage rankings (top 100 each, one best parse per character), mage appearances total **Arcane 84, Fire 16, Frost 15**. — [rankings, e.g. Bandalar](https://foreverlogs.gg/rankings/damage/249790?phase=2)
- **Best mage rank per boss (all classes, ranking pages, 2026-12-12):**
  - Bandalar: #2 Suo (Arcane) 1,181, 2026-12-10. Also #4 Honey 1,150, #9 Neilotha 1,033 and #10 Alhayza 1,031, all Arcane. Seven of the top 20 are Arcane mages. Best Frost: #17 Nina 969. Best Fire: #100 Killogic 789.
  - Onyxia: #3 Gandalf (Arcane) 729, logged 2026-12-12. Best Frost: #85 Abba 466. No Fire in the top 100.
  - Ancient of Decay: #6 Korz (Arcane) 696.
  - Elder Minderel: #4 Nem (Arcane). Tracker Stillwind: #6 Nem (Arcane). Anara Chillwind: #8 Nem (Arcane) 740.
  - Well of Sorrow: #8 Batica (Fire) 802.
  - Chillhowl: #11 Narelek (Arcane) 631.
  - Elder Tangleclaw: #18 Batica (Fire) 563, then #19 Padmaster (Arcane) 563.
  - Khalith: #19 Padmaster (Arcane) 577.
  - Amethrax: #20 Narelek (Arcane) 633.
  - Gharalis: #25 Tayroum (Arcane) 656.
  - Sylvestris: #29 Frosty (Arcane) 636.
  - Old Gloomlurker: #39 Temps (Arcane) 655.
  - Sources: [Bandalar](https://foreverlogs.gg/rankings/damage/249790?phase=2&location=Hyjal+Summit), [Onyxia](https://foreverlogs.gg/rankings/damage/10184?phase=2&location=Onyxia%27s+Lair), [Old Gloomlurker](https://foreverlogs.gg/rankings/damage/250070?phase=2&location=Hyjal+Summit), [Gharalis](https://foreverlogs.gg/rankings/damage/250075?phase=2&location=Hyjal+Summit), [Chillhowl](https://foreverlogs.gg/rankings/damage/259867?phase=2&location=The+Barrow+Deeps), [Khalith](https://foreverlogs.gg/rankings/damage/259902?phase=2&location=The+Barrow+Deeps), [Amethrax](https://foreverlogs.gg/rankings/damage/259907?phase=2&location=The+Barrow+Deeps), [all-bosses](https://foreverlogs.gg/rankings/damage/all-bosses)
- **#1 per boss is never a mage.** It is Subtlety Rogue on 8 of 14 bosses. Demonology Warlock (Audio, 1,197) tops Bandalar and Affliction Warlock tops Khalith. — [all-bosses](https://foreverlogs.gg/rankings/damage/all-bosses)
- **Mage in the DPS All Stars.** The home page "DPS All Stars" top 10 on 2026-12-12 is Jeana 470, Tezeta 434, Dragnial 425, Faerrum 424, Unluckee 414, Frosty 411, Megaded 404, Hardlol 400, Mcjesus 395, Rek 393. "Frosty" is a mage name in the rankings: Frosty-Hog and Frosty-Bangers are both Arcane 31/16/3. I could not confirm which Frosty this is or the classes of the others. — [foreverlogs.gg/home](https://foreverlogs.gg/home)

### Inferences
- Arcane's lead over the other mage specs is now large and it holds on almost every boss. Mages as a class are still below Rogues, Warlocks, Enhancement, Shadow, Retribution and Hunters in median raid DPS.
- The class looks "mid" mostly because of Frost and Fire. Arcane's top end (P95 909, max 1,181) is in the same range as Demonology (P95 1,048) and Subtlety (P95 946).

### Gaps
- forever.warcraftlogs.com was not re-tried. It was blocked or timed out in the earlier session, and the instructions say to skip it. There is no cross-check with a second log site.
- The statistics and rankings pages sometimes disagree. On Well of Sorrow, statistics give Fire a max of 927 (n=2), but the ranking page's best Fire is Batica at 802. Possible reasons: different rebuild times, or statistics counting a parse that rankings do not. Unresolved.
- Day 4 (from 2026-12-12 10:00 UTC) showed 0 parses when read. Kills from the morning of 12-12 may not be included yet (rankings rebuild every 30 min, per the FAQ).

## Q2. Arcane vs Frost gap (%), per boss and on average; consistency; which bosses favour which spec

### Takeaway
Over the whole phase, Arcane leads Frost by **+23% on average DPS, +29% on median and +29% at P95** (n=166 vs 61). It also leads Fire by +15% avg and +12% median. Per boss, the Arcane-over-Frost gap on average DPS runs from **0% (Onyxia)** to **+70% (Gharalis)**. Averaged over the 8 bosses where both specs have n≥3, the gap is **+32% on avg and +37% on median**. **Onyxia is the only boss where Frost is level with Arcane.** Frost even has a higher median there (377 vs 332, −12% for Arcane), and it is by far the longest fight (778 s on average vs about 160–410 s elsewhere).

### Cited Findings
Gaps were computed from the statistics JSON for each boss (read on 2026-12-12). Format: Arcane vs Frost on avg / median / P95, with n(A)/n(Frost). — [statistics per boss](https://foreverlogs.gg/statistics?phase=2&boss=10184)

| Boss | A vs Frost avg | median | P95 | n A / Frost | A vs Fire avg / median |
|---|---|---|---|---|---|
| All bosses | **+23%** | **+29%** | +29% | 166 / 61 | +15% / +12% |
| Bandalar | +17% | +21% | +19% | 28 / 13 | +22% / +34% |
| Ancient of Decay | +42% | +49% | +52% | 17 / 4 | +14% / +10% |
| Old Gloomlurker | +45% | +38% | +41% | 25 / 8 | +32% / +32% |
| Gharalis | +70% | +102% | +42% | 11 / 6 | +26% / +31% |
| Chillhowl | +25% | +36% | +29% | 22 / 4 | +53% / +117% (Fire n=2) |
| Elder Tangleclaw | +19% | +19% | +48% | 6 / 3 | −4% / +43% (Fire n=2) |
| Khalith | +38% | +42% | +87% | 6 / 2 | +20% / +53% |
| Amethrax | +37% | +40% | +46% | 10 / 3 | +52% / +51% (Fire n=1) |
| Well of Sorrow | +45% | +64% | +30% | **1** / 2 | −3% / +45% |
| Anara Chillwind | +100% | +94% | +183% | 4 / **1** | – |
| **Onyxia** | **−0% (358 vs 360)** | **−12% (332 vs 377)** | +21% | 27 / 15 | +62% / +237% (Fire n=2) |
| Sylvestris, Elder Minderel, Tracker Stillwind | no Frost parse | | | 7 / 1 / 1 Arcane | |

- **Consistency (median vs top), all bosses.**
  - Arcane: median 490 is 54% of its P95 (909). Its P25–P75 range is 359–611.
  - Frost: median 381 is 54% of its P95 (706). P25–P75 is 306–476.
  - Fire: median 439 is 57% of its P95 (769). P25–P75 is 307–529.
  - So the specs have similar relative spread. Arcane's whole distribution is shifted up: its P25 (359) is above Frost's P25 (306), and its median (490) is above Frost's P75 (476). — [statistics](https://foreverlogs.gg/statistics?phase=2)
- **Onyxia details.** Arcane 358 / 332 / P75 446 / P90 555 / max 729 (n=27). Frost 360 / 377 / P75 399 / P90 422 / max 466 (n=15). Arcane has the higher ceiling (P75 and above); Frost has the higher floor and median. The average fight is 778 s, against 163–413 s for every other boss. — [Onyxia statistics](https://foreverlogs.gg/statistics?phase=2&boss=10184); [Onyxia rankings](https://foreverlogs.gg/rankings/damage/10184?phase=2&location=Onyxia%27s+Lair)
- **Bandalar is the best boss for Arcane.** Median 811, avg 761, 6th of 20 DPS specs by avg and 5th by median. It is also Frost's best boss (avg 648) and has the smallest Arcane–Frost gap outside Onyxia (+17%). — [Bandalar statistics](https://foreverlogs.gg/statistics?phase=2&boss=249790)
- **Damage counts all targets (no damage rules).** In the ranked Arcane parses, Arcane Explosion is 19.3% of damage and Flamestrike 2.8% (see Q3 below). AoE on adds therefore feeds the Arcane numbers. — [FAQ](https://foreverlogs.gg/faq); report spell breakdowns (Q3)

### Inferences
- **Long fight → Frost catches up.** Onyxia is the only fight longer than about 7 minutes and the only one where Frost ties Arcane. That fits Arcane being mana-limited: per the earlier notes, Wowhead says Arcane performance depends on fight length, and Arcane Blast costs +100% per stack. It also fits Frost's cheap, steady Frostbolt damage. This is an inference: the logs show the correlation, not the cause. With one long boss, it is a single data point.
- **Short fights, burst and add-heavy fights favour Arcane most.** The biggest gaps are Gharalis (222 s, +70%), Old Gloomlurker (+45%) and Ancient of Decay (+42%). Arcane Power burst and all-damage counting of Arcane Explosion on adds both help Arcane. I could not verify each boss's mechanics (adds, movement) from the logs. No Forever boss journal was read in this task.
- **Fire immunity / frost resistance.** I found no boss on Forever Logs where Fire collapses because of immunity, and no frost-resistant boss pattern. Fire's sample is n≤9 per boss. Fire's bad Onyxia line (median 98, n=2) is too small to mean anything. Onyxia is not shown as fire-immune in any source I read: unverified.
- **Fire vs Arcane is murky** because the spec labels mix builds. An Arcane-Fire hybrid that skips Arcane Power in a fight is labelled "Fire" (see the method notes). Fire's numbers may include some hybrid players, and the reverse can happen too.

### Gaps
- Per-boss Frost samples are tiny: n=1–4 on 8 of the 11 bosses where Frost appears. Only Bandalar (13), Onyxia (15) and Old Gloomlurker (8) have Frost n≥8. Treat the per-boss % gaps outside Bandalar and Onyxia as anecdotal.
- No boss-only (single-target) DPS view could be obtained. The "All Targets" toggle had no effect by URL, and the FAQ says no damage rules exist. Cleave and AoE padding cannot be separated from single-target DPS.
- I found no boss-mechanics source (adds, movement, resistances) for the new Forever raid bosses in this task.

## Q3. Talent builds of top-ranked mages; Frostfire, Frostbolt vs Arcane Missiles/Blast usage

### Takeaway
The combat log records talent points per tree, and Forever Logs shows them in each report's roster. I checked all 48 reports that contain a top-100 mage parse (82 mages in those reports). **Every Arcane-labelled ranked mage with a talent snapshot runs 31/16/3.** This is the Arcane-Fire hybrid, the logged form of the guides' "32/16/3"; see the inference below on the missing point. The only exceptions are 33/14/3, 34/13/3 and, among non-ranked mages, 35/12/3. Fire-labelled ranked mages run Deep Fire 16/32/3 (or 17/31/3, 15/33/3). Frost-labelled ranked mages run **deep Frost with an Arcane sub-spec (18/0/33, 19/0/32, 12/0/39, 13/0/38, 18/2/31, 12/4/35)**. **No ranked mage runs a Frostfire build** (Fire and Frost both deep). Frostfire Bolt is only 3.6% of ranked Frost mages' damage.

### Cited Findings
- Builds come from the combat log, not an addon: "the game client records each player's gear and talents in the combat log itself, so the parsed report shows builds." — [FAQ](https://foreverlogs.gg/faq)
- **Ranked Arcane mages and their builds (report rosters, 2026-12-12):**
  - 31/16/3: Suo (#2 Bandalar, 1,181), Honey (#4 Bandalar, 1,150), Neilotha (#9 Bandalar), Korz (#6 Ancient of Decay, #11 Bandalar), Lpebony (#15 Bandalar), Gandalf (#3 Onyxia, 729), Padmaster (#19 Khalith, #19 Tangleclaw), Tayroum, Orsay, Gorok, Langussi, Frosty (×2 characters), Tharlask, Khadivh, Odell and about 20 more.
  - 33/14/3: Sabsi. 34/13/3: One.
  - Some ranked Arcane mages had no talent snapshot in the report: Alhayza, Narelek, Nem, Temps, Fake, Draxos.
  - Count among all 82 mages in these reports, by active build: **31/16/3 ×39**, no snapshot ×20, 18/0/33 ×6, 16/32/3 ×4. Singles: 17/31/3, 19/0/32, 17/0/34, 15/33/3, 0/5/46, 14/0/37, 12/0/39, 35/12/3, 13/0/38, 33/14/3, 18/2/31, 34/13/3, 12/4/35.
  - Source: Forever Logs report pages (combatants roster), e.g. [report 3335 (Suo)](https://foreverlogs.gg/reports/3335), [report 3456 (Honey)](https://foreverlogs.gg/reports/3456), [report 3427 (Gandalf)](https://foreverlogs.gg/reports/3427)
- **Ranked Fire mages:**
  - Killogic 16/32/3 (#49 Ancient of Decay, #72 Gharalis, #100 Bandalar).
  - Deadbroone 16/32/3, Contrôleur 16/32/3, Daiden 17/31/3, Kyb 15/33/3.
  - Batica (#8 Well of Sorrow, 802) and Narelek (Fire on Khalith, Arcane elsewhere): no snapshot.
  - Source: [report 3377](https://foreverlogs.gg/reports/3377), [report 3354](https://foreverlogs.gg/reports/3354)
- **Ranked Frost mages:**
  - Nina (#17 Bandalar, 969): two snapshots, 17/31/3 and 18/0/33, so she has dual spec and the label could be ambiguous.
  - Blazedmagic 19/0/32 (#76 Ancient of Decay).
  - Inoue 18/0/33 (#67 Amethrax, #36 Well of Sorrow).
  - Abba 12/0/39 (#85 Onyxia, 466).
  - Rouaf 13/0/38, Voldimor 18/2/31, Papa 12/4/35. Widah: no snapshot.
  - Source: [report 3356](https://foreverlogs.gg/reports/3356), [report 3385](https://foreverlogs.gg/reports/3385), [report 3400](https://foreverlogs.gg/reports/3400)
- **Damage by spell, summed over the boss encounters in each report's default view, for ranked mages only:**
  - **Arcane-labelled** (37 character-reports): Arcane Missiles 19.6% (4,602 casts), Arcane Explosion 19.3%, Arcane Wrath 15.1% (1,740 casts), Arcane Blast 14.1% (4,424 casts), Fire Blast 11.3%, Pyroblast 9.4% (1,032 casts), Flamestrike 2.8%, Ignite 2.5%, Blizzard 2.4%, Fireball 1.5% (928 casts, consistent with the rank-1 Fireball filler), Scorch 0.3%. About 25% of Arcane-build damage is Fire school.
  - **Fire-labelled** (9): Pyroblast 22.7%, Scorch 20.4% (1,443 casts), Fire Blast 18.8%, Fireball 9.8%, Ignite 8.2%, Arcane Missiles 6.2%, Arcane Explosion 4.0%, Arcane Blast 3.3%, Arcane Wrath 2.3%.
  - **Frost-labelled** (6): **Frostbolt 47.0%** (1,006 casts), Blizzard 19.8%, Cone of Cold 10.7%, Ice Lance 6.6% (70 casts), Arcane Missiles 5.8%, **Frostfire Bolt 3.6%** (101 casts), Arcane Explosion 3.4%, Ice Barrier 48 casts.
  - Source: Forever Logs report spell-damage breakdowns, e.g. [report 3335](https://foreverlogs.gg/reports/3335), [report 3385](https://foreverlogs.gg/reports/3385)

### Inferences
- **"32/16/3" in the guides is "31/16/3" in the logs.**
  - Every Arcane-heavy build logged sums to 50 points: 31/16/3, 33/14/3, 34/13/3, 35/12/3.
  - Fire and Frost builds sum to 51: 16/32/3, 18/0/33.
  - So one Arcane-tree point is probably not counted by the combat-log talent record, or it is a talent the parser cannot see. The build is very likely the same as Wowhead's Arcane Fire 32/16/3. Unverified.
- Top Arcane mages play the Wowhead Arcane-Fire priority: Missile Barrage Arcane Missiles, Arcane Blast, Arcane Wrath, Fire Blast, then Heating Up into Pyroblast. Fire spells make up about a quarter of their damage.
- **Frostfire.** The hybrid seen in theorycraft is essentially absent from top raid logs on 2026-12-12. Frost players run Frostbolt-centric deep Frost with an Arcane sub-spec. Frostfire Bolt appears only as a minor cast (it is a level-40 trainer spell open to any spec). This fits the 2026-12-01 hotfix that removed Frostfire Bolt's double benefit from Arcane Blast stacks (earlier notes, §7).
- Deep Frost's 20% Blizzard and 11% Cone of Cold come from all-target counting, so Frost's single-target DPS is probably even lower than its headline numbers.

### Gaps
- About 25% of the mages (20 of 82) had no talent snapshot, including some top Arcane parses (Alhayza, Narelek, Nem). The site does not expose individual talent choices, only points per tree (`talents: {}` is empty). So 31/16/3 variants (which talents exactly) cannot be compared.
- The spell breakdown covers only the encounters in each report's default view (about the first 3 boss encounters), not every kill. Sample: 37 Arcane, 9 Fire and 6 Frost character-reports.

## Q4. Change since the 2026-12-10 baseline

### Takeaway
The picture has **moved strongly toward Arcane**. On 12-10, Frost looked almost even with Arcane in aggregate (avg 498 vs 506). By 12-12, with about 4× the mage sample, Frost fell to 412 avg / 381 median (−17% / −7%) and dropped to **last** among DPS specs. Arcane's median rose from 451 to 490 (+9%) and Fire improved (median 240 → 439). The Onyxia tie between Arcane and Frost persists.

### Cited Findings
- **Baseline as read on 2026-12-10** (earlier notes, Entire Phase, n not shown then):
  - Arcane 506 avg / 451 median / P95 973 / max 1,031, chart order 10th.
  - Frost 498 / 408 / P95 782 / max 782, 7th.
  - Fire 382 / 240 / P95 743, 16th.
  - Demonology 703 / 580.
  - Onyxia: Arcane 345 / 332 / max 563; Frost 330 / 332 / max 404.
  - — [earlier notes, 02_specs_logs_rotation.md §2](https://foreverlogs.gg/statistics?phase=2)
- **Now (2026-12-12, Entire Phase):**
  - Arcane 507 / 490 / P95 909 / max 1,181 (n=166).
  - Frost 412 / 381 / P95 706 / max 969 (n=61).
  - Fire 440 / 439 / P95 769 / max 927 (n=44).
  - Demonology 565 / 493 (n=30).
  - Onyxia: Arcane 358 / 332 / max 729 (n=27); Frost 360 / 377 / max 466 (n=15).
  - — [statistics](https://foreverlogs.gg/statistics?phase=2), [Onyxia statistics](https://foreverlogs.gg/statistics?phase=2&boss=10184)
- **Change in percent (12-10 → 12-12):**
  - Arcane: avg +0%, median +9%.
  - Frost: avg −17%, median −7%.
  - Fire: avg +15%, median +83%.
  - Demonology: avg −20%, median −15%. The top of the chart regressed too as more average players uploaded.
  - Arcane vs Frost gap: avg −2%/+2% → **+23%**; median +11% → **+29%**.
- **By raid day.** Forever Logs "days" run 10:00–10:00 UTC; week 7 starts 2026-12-09 10:00 UTC. Format: Arcane / Frost / Fire, avg-median (n). — [statistics, week 7 / day N](https://foreverlogs.gg/statistics?phase=2&week=7&day=2)
  - Day 1 (12-09 10:00 → 12-10 10:00): Arcane 486-412 (32), Frost 498-408 (10), Fire 390-390 (7). Arcane vs Frost: −2% avg, +1% median. Frost's day-1 row exactly matches the 12-10 baseline (498 / 408 / max 782), which confirms the baseline was essentially day-1 data.
  - Day 2 (12-10 → 12-11): Arcane **562-554 (87)**, Frost 425-384 (28), Fire 456-457 (27). Arcane vs Frost: **+32% avg, +44% median**. Arcane is 8th of 20 DPS specs that day; Frost is last (20th).
  - Day 3 (12-11 → 12-12): Arcane 419-409 (47), Frost 359-347 (23), Fire 432-323 (10). Arcane vs Frost: +17% avg, +18% median. Day 3 is lower overall, probably because of new, harder bosses and newer guilds. Arcane is 14th of 19.
  - Day 4 (from 12-12 10:00): no parses yet when read.
  - Total parses, all specs: day 1 = 495, day 2 = 1,555, day 3 = 820.

### Inferences
- The 12-10 "Frost ≈ Arcane" result was a day-1 artefact: n=10 Frost parses, mostly from early, easy bosses. It has not held as the sample grew. Arcane's lead over Frost has been stable at about +17–32% (avg) on each later day.
- Day-to-day levels move with the boss mix (day 3 added harder or new bosses). Compare specs within the same day, not absolute DPS across days.

### Gaps
- Per-boss day-by-day splits were not pulled, so I cannot say whether the Onyxia tie changed over time beyond the totals above.
- The 12-10 baseline's parse counts were never recorded. Day-1 n values from today's data (Arcane 32, Frost 10, Fire 7) are the closest proxy. Late uploads of day-1 kills mean they differ from what was visible on 12-10 (for example, Arcane's day-1 avg is now 486, against the 506 read on 12-10).
