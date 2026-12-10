# Stuff BiS et progression du mage dans WoW Forever (état au 10/12/2026)

Notes de recherche, rédigées le 2026-12-10. Les noms d'objets sont en anglais, avec le français entre « ». Les ID renvoient à `https://www.wowhead.com/forever/item=ID`, et en français à `https://fr.wowhead.com/forever/item=ID`.

**Méthode et limites**
- Pages Wowhead lues en Chromium headless (Playwright), car WebFetch ne renvoyait que le gabarit de page.
- Stats et noms FR récupérés par le service d'infobulles Wowhead (`nether.wowhead.com/forever/tooltip/item/ID`, `?locale=2` pour le frFR).
- Un nom FR entre crochets `[...]` signifie que l'objet n'est pas localisé dans la base Forever de Wowhead. Pour les objets hérités de Vanilla, le nom FR vient alors de la base Wowhead Classic (`nether.wowhead.com/classic/tooltip/item/ID?locale=2`).

**Sites inaccessibles ou vides**
- Icy Veins (HTTP 403).
- Guide T1 de Method (404).
- API de recherche Wowhead (bloquée ; recherche faite via la page HTML).
- Page « Raids overview » de Wowhead : captcha au premier essai, réussie au second.
- Aucun guide français JudgeHype ou Millenium trouvé.

---

## 1. Qu'est-ce que WoW Forever et quelle phase est en cours ?

### Takeaway
WoW Forever est une nouvelle branche de WoW Classic, sortie le 4 novembre 2026, plafonnée au niveau 60 de façon permanente. Elle apporte de nouvelles zones, de nouveaux donjons, la race Skyborne et des sorts et talents retouchés. La **Phase 1** est en cours : les raids Barrow Deeps (10 joueurs), Hyjal Summit (20) et Onyxia's Lair (40) sont ouverts depuis le **9 décembre 2026, 15:00 PST**. Le patch est le 1.60.1.

### Cited Findings
- « World of Warcraft: Forever is a new evolution of WoW Classic, and was released on November 4th, 2026 », niveau max 60 permanent. — [Wowhead, Forever Overview (Nodge, maj 2026/12/04)](https://www.wowhead.com/forever/guide/overview-features-zones-raids)
- Contenu ajouté :
  - Nouvelles zones : Mount Hyjal (60), Shen'Dralas, Riverglades (36-44) et Zephras Isle (1-12).
  - 9 nouveaux donjons, dont Alcaz Island Prison (48-53), Blackmaw Hold (55-60) et Shaper's Terrace (58-60).
  - Race Skyborne, transmo optionnelle, système Legacy, nouveau classement PvP saisonnier et champ de bataille Darkspear Islands (15v15).

  — [Wowhead Overview](https://www.wowhead.com/forever/guide/overview-features-zones-raids)
- Les trois raids ont ouvert le 9 décembre 2026 à 15:00 PST, avec un verrouillage hebdomadaire.
  - Hyjal Summit : 13 boss, 20 joueurs, pas d'harmonisation.
  - Barrow Deeps : 8 boss dont 3 bloqués par la réputation The Watchers ; 10 joueurs ; entrées à Hyjal, Winterspring et Blackmaw Hold.
  - Onyxia : 40 joueurs, harmonisation par le Drakefire Amulet, tuable une fois par semaine.
  - Le raid Scarlet Enclave est confirmé « pour le futur », sans date.

  — [Wowhead, Raids Overview (Serenal, maj 2026/12/09)](https://www.wowhead.com/forever/guide/raids-overview-hub-dates-locations)
- Les objets de raid sont d'item level 65 ; les objets « chaser » de chaque boss sont d'ilvl 75. — [Wowhead, Barrow Deeps Loot (maj 2026/12/10)](https://www.wowhead.com/forever/guide/raids/barrow-deeps/rewards-loot-item-levels) ; [Wowhead, Hyjal Summit Loot](https://www.wowhead.com/forever/guide/raids/hyjal-summit/rewards-loot-item-levels)
- Le guide BiS Frost de Wowhead est daté « Patch 1.60.1 », mis à jour le 2026/12/06. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Les serveurs n'ont pas de royaume : on choisit une région et un type de jeu (Normal, PvP, RP ou Hardcore). — [VGTimes](https://vgtimes.com/gaming-news/167552-world-of-warcraft-forever-will-drop-separate-servers-for-one-regional-mega-server.html) ; [wowforever.co (site de fans)](https://wowforever.co/servers/)

### Inferences
- Le 10/12/2026, on est au tout début de la Phase 1 raid. Le « pré-BiS » donjon reste donc la référence principale. Les listes BiS raid ne sont pas encore établies par les guides de référence : le tableau « Raid Best in Slot » de Wowhead indique « This will be filled out when more is known… ».

### Gaps
- Pas de calendrier officiel des phases suivantes, en dehors de Scarlet Enclave sans date.
- Les tables de loot de raid sont encore incomplètes, avec plusieurs boss marqués « - » ou sans liste.

---

## 2. BiS par emplacement : donjon / pré-raid (Frost en priorité)

### Takeaway
Wowhead (Porom, mage expert, 2026/12/06) propose trois onglets : « Pre-Raid BiS » (sans contrainte de budget), « Best for Budgeted Time » (farmable dans BRS, Scholomance et Stratholme) et « Raid BiS » (vide).

Le cœur du pré-BiS :
- le set **T0.5 Sorcerer's Regalia** ;
- les **craft de couture** Robe et Belt of the Archmage ;
- quatre objets achetés en **Tarnished Undermine Real** chez Pix Xizzix (Strangleronce/STV) : Arcanoweave Cloak, Channeler's Ring, Weakness Analyzer et Magician's Cord ;
- le trinket de quête UBRS **Eye of the Beast** ;
- une arme au choix : **Elemental Mage Staff** (BoE, objet mondial), **Sageblade** (forge) ou **Witchblade**.

### Cited Findings

**Frost : tableau « Pre-Raid BiS » de Wowhead (sans contrainte de budget)** — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

| Emplacement | Objet (FR) | ID | Source |
|---|---|---|---|
| Tête | Sorcerer's Crown « Couronne du sorcier » | 226935 | Quête T0.5 « Saving the Best for Last » (Ironforge) |
| Cou | Nacreous Shell Necklace « Collier de coquillages nacrés » | 22403 | Cannon Master Willey, Stratholme |
| Épaules | Sorcerer's Mantle | 226936 | Quête T0.5 « Anthion's Parting Words » |
| Dos | Arcanoweave Cloak « Cape en tisse-arcane » | 272411 | Pix Xizzix (STV), 75 Tarnished Undermine Real |
| Torse | Robe of the Archmage « Robe de l'archimage » | 14152 | Couture (voir §5) |
| Poignets | Sorcerer's Bindings | 226929 | Quête T0.5 « An Earnest Proposition » |
| Mains | Sorcerer's Gauntlets | 226930 | Quête T0.5 « Just Compensation » |
| Taille | Belt of the Archmage « Ceinture de l'archimage » | 18405 | Couture, BoE |
| Jambes | Sorcerer's Leggings | 226933 | Quête T0.5 « Anthion's Parting Words » |
| Pieds | Sorcerer's Sandals | 226931 | Quête T0.5 « Anthion's Parting Words » |
| Bague 1 | Channeler's Ring « Anneau de canaliste » | 272406 | Pix Xizzix, 75 Reals |
| Bague 2 | Songstone of Ironforge « Pierre chantante d'Ironforge » (Horde : Eye of Orgrimmar, 12545) | 12543 | Quête BRD « The Princess's Surprise » / « The Princess Saved? » |
| Trinket 1 | Eye of the Beast « Oeil de la Bête » | 13968 | Quête UBRS « General Drakkisath's Demise » (Alliance) / « For The Horde! » (Horde) |
| Trinket 2 | Weakness Analyzer « Analyseur de faiblesse » | 272438 | Pix Xizzix, 125 Reals |
| Arme | Elemental Mage Staff « Bâton de mage élémentaire » | 944 | BoE, objet mondial |
| Baguette | Wand of Biting Cold « Baguette du froid mordant » | 19108 | Alterac Valley, « Hero of the Stormpike/Frostwolf » |

- Bonus du set Sorcerer's Regalia : 3 pièces +8 MP5 ; 4 pièces 5 % de chance de rendre 200 mana par sort ; 6 pièces +23 puissance des sorts. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Dans le tableau récapitulatif, le trinket 2 est **Draconic Infused Emblem** (22268, « Emblème draconique imprégné », General Drakkisath, UBRS), alors que le gear planner affiche **Weakness Analyzer**. Ce petit désaccord interne à la page est à signaler. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

**Frost : tableau « Best for Budgeted Time » de Wowhead (farm de BRS, Scholomance et Stratholme, puis achats en Reals)** — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

| Emplacement | Objet (FR) | ID | Source |
|---|---|---|---|
| Tête | Spellweaver's Turban « Turban de tisse-sort » | 22267 | General Drakkisath, UBRS |
| Cou | Nacreous Shell Necklace | 22403 | Cannon Master Willey, Stratholme |
| Épaules | Burial Shawl « Châle funéraire » | 18681 | Tous les boss de Scholomance (partie basse) |
| Dos | Arcanoweave Cloak | 272411 | 75 Reals |
| Torse | Magister's Robes « Robe de magistère » | 16688 | General Drakkisath, UBRS |
| Poignets | Magister's Bindings « Manchettes de magistère » | 16683 | BoE, Blackrock Spire |
| Mains | Hands of Power « Mains de puissance » | 13253 | Quartermaster Zigris, LBRS |
| Taille | Magician's Cord « Corde de magicien » | 272393 | Pix Xizzix, 100 Reals |
| Jambes | Magister's Leggings « Jambières de magistère » | 16687 | Baron Rivendare, Stratholme |
| Pieds | Kayser's Boots of Precision « Bottes de précision de Kayser » | 22231 | War Master Voone, LBRS |
| Bagues | Channeler's Ring (75 Reals) et Rune Band of Wizardry « Anneau runique de sorcellerie » | 272406 / 22339 | Pix Xizzix / Lord Valthalak, UBRS |
| Trinkets | Eye of the Beast et Draconic Infused Emblem | 13968 / 22268 | Quête UBRS / Drakkisath |
| Main droite | Witchblade « Dague sorcière » | 13964 | Darkmaster Gandling, Scholomance |
| Main gauche | Tome of the Lost « Tome des Egarés » | 22253 | General Drakkisath |
| Baguette | Bonecreeper Stylus « Stylet d'os » | 13938 | Darkmaster Gandling |

- Le gear planner du set budget utilise Weakness Analyzer en trinket 2 et l'enchantement « Enchant Weapon - Revelation ». — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

**Classements par emplacement (Frost, Wowhead) : alternatives pré-BiS faciles** — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- **Tête** :
  - Crimson Felt Hat (18727, « Chapeau de feutre cramoisi », Magistrate Barthilas, Stratholme) ;
  - Cowl of Dark Ambition (280072, Unbound Spirit, Blackmaw Hold) ;
  - Magister's Crown (16686, Gandling) ;
  - Red Mageweave Headband (couture, BoE) ;
  - Magister Cowl (270099, Divino-matic Rod, Zul'Farrak).
- **Épaules** :
  - Mantle of the Timbermaw (19050, « Mantelet des Grumegueules », couture BoE avec réputation Timbermaw ; classé « BiS » à égalité avec le T0.5 pour la plupart des joueurs) ;
  - Soulstealer Mantle (Ramstein, Stratholme) ;
  - Thuzadin Mantle (Rivendare) ;
  - Rotgrip Mantle (Maraudon) ;
  - Sunderseer Mantle (Crystal Fang, LBRS).
- **Dos** :
  - Spritecaster Cape (11623, « Cape de l'esprit follet », Houndmaster Grebmar, BRD) ;
  - Shroud of the Exile (15421, « Voile de l'exil », quête « In Dreams », Western Plaguelands).
- **Torse** :
  - Robes of Dark Summons (280057, Impaan the Imprisoner, Blackmaw Hold ; « farming Blackmaw is probably the easiest option ») ;
  - Alanna's Embrace (13314, Ras Frostwhisper, Scholomance) ;
  - Robe of Everlasting Night (Immol'thar, DM) ;
  - Robes of the Royal Crown (Thaurissan, BRD) ;
  - Freezing Lich Robes (Ras Frostwhisper).
- **Poignets** :
  - Dryad's Wrist Bindings (19595, WSG exalté) ;
  - Sublime Wristguards (18497, Guards Slip'kik et Mol'dar, DM) ;
  - Manacle Cuffs (11962, « Bracelets de prisonnier », quête « The Love Potion », BRD) ;
  - Runecloth Cuffs (couture).
- **Mains** :
  - Gloves of Spell Mastery (14146, « Gants de maîtrise magique », couture BoE) ;
  - Hands of Power (Zigris, LBRS) ;
  - Compound Gloves (BoE sur les trash d'Alcaz Prison) ;
  - Magister's Gloves (BoE sur les trash de Scholomance).
- **Taille** :
  - Ban'thok Sash (11662, « Echarpe de Ban'thok », Ok'thor the Breaker, arène de BRD) ;
  - Magician's Cord (100 Reals) ;
  - Stormpike Cloth Girdle (AV honoré).
  - Le guide précise : « Crafted waist here is super expensive and not practical, BRD or the belt from the vendor is probably your best bet. »
- **Jambes** :
  - Sentinel's / Outrider's Silk Leggings (WSG exalté) ;
  - Magister's Leggings (Rivendare) ;
  - Skyshroud Leggings (13170, « Pantalon du voile céleste », Highlord Omokk, LBRS) ;
  - Leggings of Curation (280025, Nanaya, Shaper's Terrace) ;
  - Incanter's Pantaloons (quête de DM).
- **Pieds** :
  - Kayser's Boots (Voone) ;
  - Dragonrider Boots (Rend, UBRS) ;
  - Omnicast Boots (Golem Lord Argelmach, BRD) ;
  - Magister's Boots (Hearthsinger Forresten, Stratholme) ;
  - Ironweave Boots (The Beast, UBRS).
- **Cou** :
  - Star of Mystaria (12103, Balnazzar) ;
  - Arcane Crystal Pendant (20037, quête de classe mage, Temple englouti) ;
  - Emberfury Talisman (Pyroguard Emberseer) ;
  - Beads of Ogre Mojo (quête de DM).
- **Bagues** :
  - Rune Band of Wizardry (Valthalak, UBRS) ;
  - Don Mauricio's Band of Domination (Gandling) ;
  - Jereman's Bauble (275738, quête « Return to Jereman », Mount Hyjal) ;
  - Seal of Rivendare ;
  - Maiden's Circle (BoE).
  - Le guide précise : « Rings shouldn't really be much of an issue ».
- **Trinkets** :
  - Jewel of the Guard Captain (270225, « Joyau de capitaine de la garde », Horde, quête « Job Opening: Guard Captain of Revantusk Village », Hinterlands) ;
  - Cleansed Vilebranch Icon (270276, « Icône vilebranche purifiée », Alliance, quête « Saving Sharpbeak », Hinterlands) ;
  - Highborne Research Tablet (260205, quête « Your Final Reward », Azshara) ;
  - Smolderweb's Eye (13213, Mother Smolderweb, LBRS) ;
  - Briarwood Reed ;
  - Royal Seal of Eldre'Thalas ;
  - Infernal Lasso ;
  - Heart of the Primeval (The Drowned City).
- **Armes une main** :
  - Sageblade (22383, « Lame feuille-de-saule », forge BoE ; « probably a better option for most people as it is useful for Arcane ») ;
  - Sageclaw / Mindfang (AB exalté) ;
  - Wit's Edge (Witchblade + Scroll of Wit) ;
  - Witchblade (Gandling) ;
  - Spellblades de Darkspear Islands (révéré).
- **Armes deux mains** :
  - Elemental Mage Staff (BoE) ;
  - Ironbark Staff (AB exalté) ;
  - Headmaster's Charge (Gandling) ;
  - Lord Valthalak's Staff of Command ;
  - Rod of the Ogre Magi (coffre tribute de DM Nord) ;
  - Nanaya's Control Spire (280023, Shaper's Terrace) ;
  - Whiteout / Crackling Staff (AV révéré).
  - Le guide précise : « I wouldn't stress too much on this choice… all this gear is temporary until raids come out. »
- **Main gauche** :
  - Tome of the Ice Lord (19310, « Tome du Seigneur de glace », AV exalté, BiS Frost) ;
  - Therazane's Touch (19315, AV exalté) ;
  - Obsidian Bauble (18316, « Colifichet en obsidienne », Pusillin, DM Est) ;
  - Tome of the Lost (Drakkisath) ;
  - Personal Spellbook (quête de classe « A Lesson in Literacy »).
- **Baguettes** :
  - Wand of Biting Cold (AV) ;
  - Bonecreeper Stylus (Gandling) ;
  - Oblivion's Touch (Death Knight Darkreaver, Scholomance) ;
  - Brilliant Wand (249385, réservée aux enchanteurs) ;
  - Ritssyn's Wand of Bad Mojo (Rivendare).
- La version Timesaver (site commercial de vente d'or) donne une autre liste pré-BiS Frost, avec des pourcentages de drop :
  - Spellweaver's Turban (Drakkisath, 22 %) ;
  - Orb of the Darkmoon (1200 tickets de Sombrelune) ;
  - Mantle of the Timbermaw ;
  - Shroud of the Exile ;
  - Robe of the Archmage ;
  - Netherfroth Cuffs (254063, couture) ;
  - Manaflare Gloves et Manaflare Boots (couture) ;
  - Belt of the Archmage ;
  - Skyshroud Leggings (Omokk, 14 %) ;
  - Rune Band of Wizardry (Valthalak, 23 %) ;
  - Don Mauricio's Band (Gandling, 13 %) ;
  - Cleansed Vilebranch Icon ou Jewel of the Guard Captain ;
  - Smolderweb's Eye (25 %) ;
  - Sageblade ;
  - Obsidian Bauble (Pusillin, 21 %) ;
  - Torch of Light (baguette d'enchantement).

  Plusieurs sources y sont « to be confirmed ». — [Timesaver Frost pre-raid BiS (maj 9/12/2026)](https://timesaver.gg/tools/wow-forever/bis/mage/frost)
- Des commentaires sur la page Wowhead contestent la liste. Un lecteur estime que les simulations sont « a mess » et que les sites BiS les recopient. Un autre relève qu'aucune liste n'atteint le cap de toucher de 17 %. — [Commentaires, Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

### Inferences
- Pour un joueur qui veut éviter d'acheter des pièces à 300-400 po, le set « Budgeted Time » de Wowhead est la cible naturelle : presque tout y est lié quand ramassé, ou s'achète en Reals.
- Le **set T0.5** est le seul gros sink de temps et d'or « optionnel ». D'après les simulations du guide Fire, il vaut environ +2,5 % de DPS (voir §3).

### Gaps
- Aucune donnée Warcraft Logs (parses) consultée sur le gear des meilleurs mages ; les raids ont ouvert la veille.
- L'auteur reconnaît que le BiS est « impossible to know currently due to Blizzard encrypting item drop data ».

---

## 3. Différences pour Fire et Arcane

### Takeaway
La base est commune aux trois spécialisations : T0.5, Arcanoweave, Channeler's Ring, Weakness Analyzer, Eye of the Beast et Robe of the Archmage. Les différences portent surtout sur trois points :
- **l'arme** : Elemental Mage Staff pour Frost et Fire, Sageblade + Therazane's Touch pour Arcane ;
- **la main gauche** : Tome of Fiery Arcana (Fire), Tome of the Ice Lord (Frost) ;
- **la ceinture** : Ban'thok Sash pour Fire.

Les deux spécialisations Fire et Arcane chiffrent l'écart entre le set budget et le BiS à environ 6 %.

### Cited Findings
- **Fire, BiS Wowhead (Foolipe, 2026/12/06)**. Pièces différentes de Frost :
  - Taille : **Ban'thok Sash** (BRD, « free and relatively easy to farm in BRD arena groups »).
  - Bagues : Channeler's Ring et Rune Band of Wizardry.
  - Trinkets : Weakness Analyzer et Eye of the Beast.
  - Arme : Elemental Mage Staff.
  - Baguette : Bonecreeper Stylus.
  - Main gauche : **Tome of Fiery Arcana** (AV exalté) quand on joue une arme une main.
  - Autres options : Eye of Flame (tête, BoE mondial), Argent Shoulders (couture), Inferno Gloves (couture), Master's Bracers of Fiery Wrath (BoE aléatoire), Courier's Clasp (cou, contre les humanoïdes), Fire Ruby (quête de classe « Destroy Morphaz »), Spirit of Aquementas (quête d'Un'Goro), Scepter of Interminable Focus (chaîne T0.5), Staff of Sorrow (280082, Mopes, Blackmaw Hold), Stoneflower Staff (Tendris, DM).

  — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- Fire, ordres de grandeur : passer du set budget au BiS donne « approximately 54dps (about 6% dps) ». Passer de la meilleure pièce standard à 4 pièces de Sorcerer's Regalia donne environ +14 DPS, puis environ +9 DPS pour 6 pièces, soit environ +23 DPS (près de 2,5 %). — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- Fire : avec l'Elemental Mage Staff, la rotation n'utilise plus Arcane Missiles, et on peut retirer Missile Barrage des talents. Un bâton accepte les parchemins de mage (+1 % critique ou +0,5 % toucher) et l'enchantement 2H Spellblasting (+65 puissance des sorts). — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- **Trinkets selon la cible (Fire et Arcane)** :
  - Contre Onyxia (dragonkin) : Draconic Infused Emblem.
  - Contre les naga ou satyres d'Hyjal et des Barrow Deeps : Highborne Research Tablet.
  - Contre les furbolgs : Scented Runewood Brooch (269741).
  - Contre les morts-vivants : Rune of the Dawn (19812, « Rune de l'Aube »).

  — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- **Arcane, BiS Wowhead (Foolipe, 2026/12/05)** :
  - Arme : **Sageblade** (forge : 12 Arcanite Bar, 2 Nexus Crystal, 2 Flask of Supreme Power, 4 Enchanted Leather).
  - Main gauche : **Therazane's Touch** (Stormpike Guard exalté, 50 « marques »).
  - Taille : Belt of the Archmage.
  - Bagues : Channeler's Ring et Songstone of Ironforge.
  - Trinkets : Eye of the Beast et Draconic Infused Emblem.
  - Baguette : Bonecreeper Stylus.

  Le set budget fait « 55 dps worse (6.4%) », et jusqu'à 66 DPS (7,61 %) avec l'arme. Le T0.5 complet vaut environ +36 DPS (près de 4 %). — [Wowhead Arcane BiS](https://www.wowhead.com/forever/guide/classes/mage/arcane/bis-gear)
- Arcane : Highborne Research Tablet et Jewel of the Guard Captain sont « only slightly worse » que les trinkets BiS, mais entièrement passifs, donc conseillés aux débutants avec Draconic Infused Emblem. — [Wowhead Arcane BiS](https://www.wowhead.com/forever/guide/classes/mage/arcane/bis-gear)
- Frost : « Spell Piercing does not increase damage for Frost when the enemy goes negative », ce que l'auteur considère comme un bug. Les verts BoE « of Frozen Wrath » sont « fairly potent at all levels ». — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

### Inferences
- Viser **Sageblade + Obsidian Bauble ou Therazane's Touch** couvre les trois spécialisations. L'Elemental Mage Staff ne sert qu'à Frost et Fire, comme le note Porom.

### Gaps
- Pas de BiS raid spécifique Fire ou Arcane publié au 10/12.

---

## 4. BiS raid (Phase 1) : ce qu'on sait des drops utiles au mage

### Takeaway
Aucun guide de référence n'a encore publié de BiS raid. Les drops pour caster ont été relevés dans les tables de loot de Wowhead et Method, avec les stats vérifiées dans les infobulles Wowhead. Les points forts pour un mage :
- le **set T1 Manaflare Regalia** ;
- **Wildweave Pants** et **Moonscribe Trousers** (Hyjal) ;
- **Webwoven Sash** et **Crown of the Hollow Queen** (Barrow Deeps) ;
- **Prism of Duality** (Hyjal) ;
- **Key to the Kingdom** et **Ancient Cornerstone Grimoire** (Onyxia) ;
- les armes Eventide Blade et Soulrip Staff (94 puissance des sorts).

### Cited Findings
- **Tier 1 « Manaflare Regalia »** (tissu, mage uniquement, ilvl 65, lié quand ramassé) : Manaflare Crown 280455, Mantle 280454, Robes 280450, Gloves 280451, Pants 280453 et Boots 280452. FR : « fuse-mana » pour les versions craftées. Bonus de set :
  - 2 pièces : +1 % toucher ;
  - 3 pièces : -5 s sur Counterspell ;
  - 4 pièces : +21 dégâts contre les élémentaires et +14 puissance des sorts ;
  - 5 pièces : -60 s sur Arcane Power, Combustion dure jusqu'à 4 critiques, +5 % de chance de Fingers of Frost.

  — [Infobulle Wowhead, Manaflare Crown](https://www.wowhead.com/forever/item=280455/manaflare-crown) ; bonus résumés aussi par [allthings.how](https://allthings.how/wow-forever-season-1-tier-sets-and-bonuses-for-every-class/)
- Exemples de stats : Manaflare Crown +21 Int, +27 puissance des sorts, +1 % crit. Manaflare Robes +20 puissance des sorts, +1,1 % toucher, +1 % crit. Manaflare Boots +27 puissance des sorts. — [Wowhead item 280455](https://www.wowhead.com/forever/item=280455), [280450](https://www.wowhead.com/forever/item=280450), [280452](https://www.wowhead.com/forever/item=280452)
- **Obtention du T1** : on ne loote pas la pièce. On loote un jeton, puis une quête envoie dans un donjon. Sources des jetons :
  - Casque : Onyxia.
  - Épaules : Kathris the Haunted (Hyjal).
  - Torse : The Wild King (Hyjal).
  - Bottes : Tracker Stillwind (Hyjal).
  - Jambes et gants : « - » (aucun boss connu).

  Les jetons sont partagés par Chasseur, Mage et Druide. — [Wowhead Hyjal Loot](https://www.wowhead.com/forever/guide/raids/hyjal-summit/rewards-loot-item-levels)
- Le jeton d'épaules lié au mage serait « Corrupted Pauldrons of the Warden ». — [CoachCarry (site commercial)](https://coachcarry.com/blog/wow-forever-hyjal-summit-loot)
- **Versions craftées du T1** (ilvl 60, BoE, « Unique-Equipped: Artisan's Tier (1) ») : Manaflare Pants 273904, Gloves 273905, Mantle 273906 et Boots 273907. Le patron Manaflare Mantle (273974) demande Couture 300 et s'achète en montant la réputation **Guardians of Hyjal**, avec une spécialisation « Shoulders ». — [Wowhead item 273974](https://www.wowhead.com/forever/item=273974) ; [273905](https://www.wowhead.com/forever/item=273905)
- **Tableau des drops caster utiles** (stats et sources tirées des infobulles et pages de loot Wowhead ; ilvl 65 sauf mention contraire) — [Wowhead Hyjal Loot](https://www.wowhead.com/forever/guide/raids/hyjal-summit/rewards-loot-item-levels) ; [Wowhead Barrow Loot](https://www.wowhead.com/forever/guide/raids/barrow-deeps/rewards-loot-item-levels) ; [Method, Phase 1 loot (10/12/2026)](https://www.method.gg/wow-forever/all-wow-forever-phase-1-raid-loot-hyjal-summit-the-barrow-deeps-and-onyxias-lair)

| Emplacement | Objet | ID | Stats clés | Source |
|---|---|---|---|---|
| Tête | Crown of the Hollow Queen | 278615 | 18 Int, 29 puissance des sorts, 3 pénétration | Chillhowl, Barrow Deeps |
| Tête | Tempestwing Circlet | 278280 | 27 Int, 1,5 % crit, 9 puissance des sorts | Sylvestris Dusksong, Hyjal (33 %) |
| Cou | King's Covenant | 278495 | 10 Int, 0,6 % toucher, 25 puissance des sorts | Source non confirmée |
| Épaules | Dreamless Sky Epaulets | 278441 | 18 Int, 1 % toucher, 20 puissance des sorts | Source non confirmée (Timesaver : « to be confirmed ») |
| Épaules (Frost) | Frozen Shoulderpads | 278312 | 12 Int, +26 dégâts de Givre | Elder Minderel, Hyjal |
| Dos | Sapphiron Drape | 17078 | 11 Int, 0,5 % crit, 16 puissance des sorts | Onyxia (8,5 %) |
| Dos | Eskhandar's Pelt | 18204 | 1 % toucher, 1 % crit | Chillhowl, Barrow Deeps |
| Torse | Robe of Withered Boughs | 278236 | 17 Int, 30 puissance des sorts | Ancient of Decay, Hyjal (11,5 %) |
| Torse | Vest of Unshackled Beasts | 278541 | 25 Int, 18 puissance des sorts, 5 pénétration | Elder Minderel, Hyjal |
| Poignets (Frost) | Manaflow Bracers | 278928 | 9 Int, +17 Givre, 5 MP5 | Source non confirmée |
| Poignets (Fire) | Black Court Bindings (ilvl 75) | 279047 | 1 % toucher, +33 Feu | Onyxia (2,1 %) |
| Poignets | Moonwake Bands | 278210 | 10 Int, 15 puissance des sorts | Bandalar, Hyjal |
| Taille | Webwoven Sash | 278659 | 24 Esprit, 1 % toucher, 13 puissance des sorts | Khalith the Dreadspinner, Barrow Deeps |
| Jambes | Wildweave Pants | 278389 | 23 Int, 1 % toucher, 26 puissance des sorts | Tracker Stillwind, Hyjal (33 %) |
| Jambes | Moonscribe Trousers | 278520 | 31 Int, 26 puissance des sorts | Time-Lost Battalion, Hyjal |
| Bague | Band of the Bound Wyrm | 278395 | 1,2 % toucher, 14 puissance des sorts | Source non confirmée |
| Bague | Darkened Apotheosis Signet | 280213 | 8 Int, 12 puissance des sorts | The Wild King, Hyjal |
| Trinket | Prism of Duality | 278304 | 1,2 % toucher + proc Nature/Arcane | Anara Chillwind, Hyjal (14 %) |
| Main droite | Eventide Blade | 278221 | 94 puissance des sorts, 1 % crit | Anara Chillwind, Hyjal |
| Deux mains | Key to the Kingdom | 228166 | 20 Int, 94 puissance des sorts, 5 pénétration | Onyxia |
| Deux mains | Soulrip Staff | 278229 | 15 Int, 94 puissance des sorts + proc | Kathris the Haunted, Hyjal |
| Main gauche | Ancient Cornerstone Grimoire | 17067 | 14 Int, 20 puissance des sorts | Onyxia (12,8 %) |
| Baguette | Wand of Forgotten Wails | 278226 | 7 Int, 13 puissance des sorts | Old Gloomlurker, Hyjal (5,4 %) |

- Timesaver publie un tableau « new epic » qu'il présente comme « not a final BiS list ». Il comprend : Manaflare Crown, King's Covenant, Dreamless Sky Epaulets, Astral Veil (dos), Manaflare Robes, Manaflow Bracers, Manaflare Gloves, Webwoven Sash, Wildweave Pants, Manaflare Boots, Band of the Bound Wyrm, Gloomrunner's Ring, Prism of Duality, Seed of Eternity, Eventide Blade, Despair's End et Wand of Forgotten Wails. — [Timesaver Frost](https://timesaver.gg/tools/wow-forever/bis/mage/frost)
  - **Attention** : deux objets de ce tableau sont inadaptés selon leurs infobulles Wowhead. Gloomrunner's Ring a Agilité et Endurance avec 1,5 % de toucher, sans puissance des sorts ([278426](https://www.wowhead.com/forever/item=278426)). Seed of Eternity est un trinket de tank : Défense, soins reçus ([278208](https://www.wowhead.com/forever/item=278208)).
- Barrow Deeps : il faut réunir 5 fragments (Brooch of the Wardens) et avoir la réputation **The Watchers** honoré pour ouvrir les 3 derniers boss. — [Wowhead Barrow Loot](https://www.wowhead.com/forever/guide/raids/barrow-deeps/rewards-loot-item-levels)
- Hyjal : le légendaire Taldramir, the Whispering Wood est un bâton de soigneur. — [Wowhead Hyjal Loot](https://www.wowhead.com/forever/guide/raids/hyjal-summit/rewards-loot-item-levels)

### Inferences
- Plusieurs pièces pré-raid restent compétitives face à l'ilvl 65 de raid, et resteront probablement dans le set au début. Comparaisons d'infobulles :
  - Arcanoweave Cloak (1 % toucher, 16 puissance des sorts) contre Sapphiron Drape (0,5 % crit, 16 puissance des sorts).
  - Channeler's Ring (1 % toucher, 9 puissance des sorts, 14 Int).
  - Weakness Analyzer (18 puissance des sorts + 5 % de crit à l'activation).
- Les grosses améliorations raid pour un mage seraient les armes à 94 puissance des sorts, les jambes, la tête et le T1. C'est une déduction faite à partir des stats, à vérifier quand les sims seront publiées.
- « Artisan's Tier (1) » indique qu'on ne peut porter **qu'une seule** pièce de T1 craftée à la fois. C'est une lecture du libellé « Unique-Equipped » de l'infobulle, à confirmer en jeu.

### Gaps
- Sources de King's Covenant, Dreamless Sky Epaulets, Manaflow Bracers, Band of the Bound Wyrm et Astral Veil non confirmées.
- Sources du T1 gants et jambes inconnues.
- Boss non listés : Council of Thorns (partiel), Ravus & Darlissa, Del'lynar Songwood et Sonya Darkhallow.
- Pas de norme de loot (soft-res, loot council) documentée spécifiquement pour Forever dans les sources lues.

---

## 5. Sources exactes des pièces craftées et coûts

### Takeaway
La **Robe of the Archmage est liée quand ramassée** dans Forever : il faut être couturier soi-même. Ceinture, Mantle of the Timbermaw, Sageblade, Gloves of Spell Mastery et Elemental Mage Staff sont BoE et coûtent environ 300 à 680 po à l'hôtel des ventes (relevé Timesaver du 10/12).

### Cited Findings
- **Robe of the Archmage** (14152) : le patron (14513, « Patron : Robe de l'archimage ») demande Couture 295 et tombe sur **Firebrand Pyromancer** (18,7 %). L'objet est « Binds when picked up », réservé au mage, ilvl 62, +1 % crit. — [Wowhead item 14513](https://www.wowhead.com/forever/item=14513)
- Composants de la robe : 12 Bolt of Runecloth, 8 Essence of Fire, 8 Essence of Air, 8 Essence of Earth, 8 Essence of Water, 2 Rune Thread et 10 Viridian Dye. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- **Belt of the Archmage** (18405, BoE) : patron 18414, Couture 295. Composants : 16 Bolt of Runecloth, 8 Ghost Dye, 8 Mooncloth, 10 Essence of Water, 10 Essence of Fire, 4 Large Brilliant Shard, 6 Rune Thread et 10 Viridian Dye. — [Wowhead item 18414](https://www.wowhead.com/forever/item=18414) ; [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- **Sageblade** (22383, BoE, forge) : 12 Arcanite Bar, 2 Nexus Crystal, 2 Flask of Supreme Power et 4 Enchanted Leather. — [Wowhead Arcane BiS](https://www.wowhead.com/forever/guide/classes/mage/arcane/bis-gear)
- **Gloves of Spell Mastery** (14146, BoE) : patron 14511, Couture 295, 2 % crit. — [Wowhead item 14511](https://www.wowhead.com/forever/item=14511)
- **Netherfroth Cuffs** (254063, lié quand ramassé, ilvl 50, +13 Givre) : patron 254064, Couture 205, réputation amicale. — [Wowhead item 254064](https://www.wowhead.com/forever/item=254064)
- Prix médians à l'hôtel des ventes relevés le 10/12/2026 (US Alliance / US Horde / EU Alliance / EU Horde) :

  | Objet | US Alliance | US Horde | EU Alliance | EU Horde |
  |---|---|---|---|---|
  | Mantle of the Timbermaw | 373 po | 385 po | 300 po | 335 po |
  | Belt of the Archmage | 559 po | 625 po | 550 po | 595 po |
  | Sageblade | 625 po | 630 po | 598 po | 679 po |
  | Torch of Light | 900 po | 600 po | — | — |

  Total « 1 449 po » pour les pièces BoE ou craftées de la liste Frost en EU Alliance. — [Timesaver Frost](https://timesaver.gg/tools/wow-forever/bis/mage/frost) (site vendeur d'or : intérêt commercial)
- **T0.5 Sorcerer's Regalia** :
  - Chaîne de quêtes : « Just Compensation » coûte 80 po ; « Anthion's Parting Words » couvre bottes, jambes et épaules ; l'étape 4 demande Argent Dawn honoré.
  - La majeure partie du coût vient des matériaux, dont des craft à temps de recharge.

  — [ConquestCapped, T0.5 (extrait de recherche)](https://conquestcapped.com/guides/wow-forever/wow-forever-tier-0-5-questline/)
  - Coût estimé à « minimum 700g+ » selon une autre source. — [Destructoid (extrait de recherche)](https://www.destructoid.com/how-to-get-tier-0-5-dungeon-sets-in-wow-forever-and-is-it-worth-the-gold/)
  - Le tableau Wowhead indique aussi « Vendor: 100 / 25 / 50 » à côté des pièces de Sorcerer, sans préciser la monnaie. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)

### Inferences
- Pour éviter de dépenser 300 à 600 po par pièce, l'ordre le plus rentable serait le suivant :
  1. Prendre la couture comme métier principal du mage, car la robe est liée quand ramassée.
  2. Farmer soi-même l'essence et le runecloth en donjon.
  3. Remplacer Mantle of the Timbermaw par Burial Shawl, Belt of the Archmage par Magician's Cord ou Ban'thok Sash, et Sageblade ou Elemental Mage Staff par Witchblade.

  Ce sont précisément les choix du set « Budgeted Time » de Wowhead.

### Gaps
- Prix de la robe, de Netherfroth Cuffs et des Manaflare craftés : aucune annonce relevée.
- Coût total du T0.5 Sorcerer non vérifié dans une source primaire.
- Recette exacte de la Torch of Light non vérifiée.

---

## 6. Ordre de farm recommandé (autonome, sans acheter de stuff)

### Takeaway
Les guides convergent sur ces points :
- les **Tarnished Undermine Reals** tombent de chaque boss de donjon, une fois par jour et par boss ;
- il faut farmer **BRS (LBRS et UBRS), Scholomance et Stratholme**, plus **BRD** pour Ban'thok Sash et la quête Princesse ;
- on dépense ensuite les Reals chez Pix Xizzix (STV) pour quatre BiS garantis, sans hasard.

### Cited Findings
- « while farming dungeons for other items, we get Tarnished Undermine Real from each boss (once a day per boss) and then can buy Arcanoweave Cloak ». — [Wowhead Arcane BiS](https://www.wowhead.com/forever/guide/classes/mage/arcane/bis-gear)
- Pour Fire, l'Arcanoweave Cloak est décrit comme « essentially a guaranteed best cloak before raids with no RNG involved ». — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- Tarnished Undermine Real (226404, « Réal de Terremine terni ») : lié quand ramassé, plafond de 250. — [Wowhead item 226404](https://www.wowhead.com/forever/item=226404)
- Prix chez Pix Xizzix (STV) : Arcanoweave Cloak 75, Channeler's Ring 75, Magician's Cord 100 et Weakness Analyzer 125 Reals, soit 375 au total. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Le set « Budgeted Time » est conçu pour qu'« You'll spend all your time in Blackrock Spire, Scholomance, or Stratholme… then using your reels to buy a few slots ». — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Pour le poignet, le guide note que « Love potion quest reward will be better/easier with Dire Maul drop being the farmable slightly better option ». Pour les gants, « LBRS gloves off Quartermaster ». — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Pour le torse, « farming Blackmaw is probably the easiest option » (Robes of Dark Summons, 31,8 % de drop selon l'infobulle). — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear) ; [Wowhead item 280057](https://www.wowhead.com/forever/item=280057)
- Une quête hebdomadaire de Pix Xizzix récompense un « Undermine Satchel » quand on a tué les boss demandés. — [Leprestore (extrait de recherche)](https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-gold-farming-guide/)
- On peut entrer 5 fois par heure dans chaque donjon. DM Est et DM Nord compteraient comme un seul donjon, selon des retours de joueurs. — [ConquestCapped, AoE farming (07/12/2026)](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)

### Inferences
Ordre proposé, déduit des sources :
1. **Quêtes faciles** :
   - Eye of the Beast (UBRS, Drakkisath) ;
   - Songstone of Ironforge ou Eye of Orgrimmar (BRD, Princesse) ;
   - Cleansed Vilebranch Icon ou Jewel of the Guard Captain (Hinterlands) ;
   - Shroud of the Exile (WPL) ;
   - Arcane Crystal Pendant (quête de classe) ;
   - Manacle Cuffs (Love Potion, BRD).
2. **BRD arène** pour Ban'thok Sash.
3. **Boucle quotidienne LBRS, UBRS, Scholomance et Stratholme** :
   - tenue Magister, Spellweaver's Turban, Kayser's, Hands of Power, Rune Band, Witchblade, Bonecreeper, Burial Shawl, Nacreous Shell ;
   - chaque boss rapporte des Reals.
4. **Achats en Reals**, dans l'ordre : Arcanoweave (75), Channeler's Ring (75), Weakness Analyzer (125), puis Magician's Cord (100).
5. **Blackmaw Hold** pour Robes of Dark Summons, ou couture pour la robe.
6. En dernier, et seulement si on a le temps et l'or : T0.5, Timbermaw, Libram of Focus (DM) et réputations PvP AV ou WSG.

### Gaps
- Pas de source sur le nombre exact de Reals par boss, au-delà de « once a day per boss ».
- Pas de source dédiée aux usages de soft-res dans les groupes Forever.

---

## 7. Faire de l'or avec un mage dans WoW Forever

### Takeaway
L'AoE du mage a été volontairement **nerfée** dans Forever : Improved Blizzard ralentit de 40 % pendant 1,5 s, contre 65 % en Classic. On ne peut plus kiter tout un donjon. Le farm reste viable avec des tirages de taille moyenne contre des rebords et des coins. Les estimations vont de 35 à 80 po/h (jusqu'à environ 100) selon l'endroit, et elles viennent de sites commerciaux.

### Cited Findings
- Spots et estimations de ConquestCapped (site qui achète et vend de l'or) :

  | Spot | Monstres | Or par heure | Dépeçage |
  |---|---|---|---|
  | Krol'dok Stronghold | Ogres 40-42, un seul gros tirage | 50 à 80, jusqu'à environ 100 | Inutile |
  | Cour de Dire Maul Nord | Gordok Mastiff | 35 à 50 (les joueurs rapportent 32 à 70) | Nécessaire |
  | Temple d'Atal'Hakkar | Dragonkin | 35 à 50 (environ 30 sans dépeçage) | Ajoute un tiers |
  | Crystal Vale, Silithus | Monde ouvert, sans limite | 25 à 35 | Inutile |

  — [ConquestCapped AoE farming](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)
- Changements Forever qui touchent le farm AoE :
  - Improved Blizzard : 40 % pendant 1,5 s (50 % pendant 2 s avec Permafrost).
  - Cone of Cold : 40 % pendant 6 s.
  - Frost Nova se brise sur les dégâts de Blizzard.
  - Arcane Concentration, Frostbite et Fingers of Frost se déclenchent moins souvent avec un rang appris plus de 12 niveaux en dessous du personnage. Les rangs bas de Blizzard ne déclenchent pas Clearcasting.
  - Revelation ne fait critiquer qu'une seule tique de Blizzard.

  — [ConquestCapped AoE farming](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)
- Build de farm : 33 points en Givre et 18 en Arcane. Équipement de farm : verts « of the Eagle » ; enchantements Boots - Minor Speed et Weapon - Revelation. — [ConquestCapped AoE farming](https://conquestcapped.com/guides/wow-forever/mage-aoe-farming/)
- Un vendeur d'or estime que le Paladin (en solo) et le Chasseur avec dépeçage farment désormais mieux que le mage. — [Timesaver blog](https://timesaver.gg/blog/wow-forever-best-class-for-gold-farming)
- Blizzard a nerfé l'AoE du mage « on purpose » pour limiter son effet sur l'économie, ce qui favorise l'AoE en groupe derrière un tank. — [Résumé de recherche : 2UpSkill](https://2upskill.com/wow-forever-mage-aoe-gold-farming-guide-best-spots-rotations-2026/) ; [Leprestore](https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-gold-farming-guide/) (non vérifié dans un communiqué Blizzard)

### Inferences
- Pour un mage couturier, la revente de Bolt of Runecloth, Mooncloth, Netherfroth et Manaflare craftés devrait être rentable : la Belt of the Archmage se vend environ 550 po. Cette hypothèse découle des prix Timesaver et n'a pas été testée.
- Choisir **couture + enchantement** (Brilliant Wand, enchantements de puissance des sorts) ou **couture + dépeçage** pour le farm à Dire Maul Nord.

### Gaps
- Pas de source primaire Blizzard sur l'intention du nerf.
- Tous les chiffres d'or par heure viennent de sites qui vendent de l'or.

---

## 8. Enchantements, gemmes et consommables

### Takeaway
Il n'y a pas de châsses ni de gemmes dans les objets relevés : les infobulles Forever consultées n'en montrent aucune. Les enchantements clés sont nouveaux ou modifiés dans Forever :
- 2H Spellblasting (+65 puissance des sorts) ;
- Weapon - Revelation ;
- Necklace - Spell Power ;
- Bracer - Greater Spellpower (+16) ;
- Arcanum of Focus (tête et jambes, +8).

Les consommables raid sont Flask of Supreme Power, Greater Arcane Elixir, Wizard Oil, Scroll of Imbue Precision et Major Mana Potion.

### Cited Findings
**Enchantements Frost recommandés par Wowhead (Porom, maj 2026/12/05)** — [Wowhead Frost Enchants & Consumables](https://www.wowhead.com/forever/guide/classes/mage/frost/enchants-consumables-pve-dps)

| Emplacement | Enchantement | Prérequis | Effet |
|---|---|---|---|
| Arme deux mains | Enchant 2H Weapon - Spellblasting (sort 1219580) | Enchantement 300 | +65 puissance des sorts |
| Arme une main | Enchant Weapon - Revelation (sort 1248805) | Enchantement 140 | Un non-critique peut donner +100 % de critique à la source suivante (« nerfed recently but is still good ») |
| Main gauche | Enchant Off-Hand - Wisdom | Enchantement 300 | +6 Int, +5 Esprit |
| Tête et jambes | Arcanum of Focus (« Arcanum de focalisation ») | Libram of Focus (18333, « Libram de focalisation ») rendu à la bibliothèque de Dire Maul | +8 puissance des sorts |
| Cou | Enchant Necklace - Spell Power | Enchantement 210 | +6 puissance des sorts |
| Torse | Enchant Chest - Major Intellect | Enchantement 290 | +10 Int (le set pré-BiS utilise « Superior Intellect ») |
| Poignets | Enchant Bracer - Greater Spellpower | Enchantement 300 | +16 puissance des sorts |
| Mains | Enchant Gloves - Frost Power | Enchantement 300 | +20 Givre |
| Pieds | Enchant Boots - Speed | Enchantement 280 | +8 % de vitesse |

- Un commentaire du 10/12 signale que la recette **Gloves - Frost Power viendrait d'AQ, pas encore en jeu**. C'est non confirmé et à vérifier. — [Commentaire, Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Le set pré-BiS utilise aussi le **Mystic Rugged Armor Kit** (252487) sur les jambes et les pieds. — [Wowhead Frost BiS](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- La liste Timesaver diffère : Cloak - Superior Defense, Chest - Major Intellect, Bracer - Greater Spellpower, Gloves - Frost Power, Boots - Greater Stamina, Weapon - Spell Power (+30) et Off-Hand - Wisdom. — [Timesaver Frost](https://timesaver.gg/tools/wow-forever/bis/mage/frost)

**Consommables raid (Frost, Wowhead)** — [Wowhead Frost Enchants & Consumables](https://www.wowhead.com/forever/guide/classes/mage/frost/enchants-consumables-pve-dps)

| Type | Objet (FR) | ID | Effet |
|---|---|---|---|
| Flacon | Flask of Supreme Power « Flacon de pouvoir suprême » | 13512 | +150 puissance des sorts |
| Nourriture | Lobster Stew (13933) ou Baked Salmon (13935) | — | +28 puissance des sorts |
| Huile | Wizard Oil « Huile de sorcier » | 20750 | +24 puissance des sorts, cumulable avec Scroll of Imbue Precision |
| Parchemins | Scroll of Imbue Precision | 277502 | +1 % crit |
| | Scroll of Protection IV | — | — |
| | Scroll of Cat Familiar | 277493 | +12 Int |
| Élixirs | Elixir of Sages, the Whale, the Owl, the Grizzly ou the Mongoose | — | +2 % crit ; ne se cumulent pas entre eux ni avec les buffs de classe, prendre le moins cher |
| | Greater Arcane Elixir « Elixir des arcanes supérieur » | 13454 | +35 puissance des sorts |
| | Greater Mageblood Elixir « Élixir magesang supérieur » | 250341 | +20 MP5 |
| | Elixir of Frost Power | 17708 | +10 Givre |
| | Elixir of the Phalanx ou Elixir of Greater Fortitude | — | Survie |
| Potions (une toutes les 2 min) | Major Mana Potion « Potion de mana majeure » | 13444 | 1 350 à 2 250 mana |
| | Major Spellblasting Potion | 250937 | +47 puissance des sorts pendant 30 s |
| | Limited Invulnerability, Free Action, Swiftness, Invisibility | — | Utilitaires |
| Mana | Mana Ruby, Dark Rune, Demonic Rune | — | Temps de recharge partagé |
| Explosifs | Goblin Sapper Charge, Dense Dynamite (ingénierie) | — | Dégâts |
| | Scroll of Greater Cryoblast | 277499 | Dégâts |
| | Stratholme Holy Water | — | Dégâts contre les morts-vivants |

- Fire : on peut utiliser Scroll of Imbue Greater Flame avec Wizard Oil sur un bâton. — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- Timesaver cite aussi Grilled Squid (13928, « Calmar grillé ») et Brilliant Wizard Oil (20749, « Huile de sorcier brillante »). — [Timesaver Frost](https://timesaver.gg/tools/wow-forever/bis/mage/frost)

### Inferences
- Les enchantements à Enchantement 300 coûtent cher pour un joueur autonome. Le set budget de Wowhead « downranks » volontairement les enchantements. Les priorités qui ne coûtent rien en or : Arcanum of Focus (libram trouvé à Dire Maul) et Revelation (Enchantement 140, composants bon marché selon ConquestCapped).

### Gaps
- Pas de confirmation de l'absence de châsses à l'échelle du jeu entier ; seuls les objets consultés ont été vérifiés.
- Coûts des enchantements non relevés.

---

## 9. Priorité de stats et cap de toucher

### Takeaway
Wowhead pose 17 % de chance de rater un boss. Les talents de Frost en couvrent 6 % pour Feu et Givre. La priorité affichée est : **toucher jusqu'à 11-12 %** (la page ajoute « vous en aurez 5-6 par les talents »), puis critique, puissance des sorts (+ Givre/Arcane), Intelligence, Esprit et Endurance. Cette page date du 29/10, quand la bêta était limitée au niveau 30, et l'auteur la qualifie de spéculative.

### Cited Findings
- Priorité : « Hit Chance until 11-12% (you'll get 5-6 from talents) > Critical Strike Chance > Spell Damage (+Frost and Arcane Damage) > Intellect > Spirit > Stamina ». L'auteur précise « purely speculative for endgame… has not been tested in-game at Level 60 » (bêta limitée au niveau 30). — [Wowhead Frost Stat Priority (maj 2026/10/29)](https://www.wowhead.com/forever/guide/classes/mage/frost/stat-priority-pve-dps)
- « As a caster, your spells have a 17% chance to miss against bosses. Frost Mages get 6% for our Fire and Frost spells and another 5% for our Arcane spells in the Arcane tree. » Pour le mage, 1 Intelligence donne 15 mana et la régénération par l'Esprit vaut 13 + Esprit/4. — [Wowhead Frost Stat Priority](https://www.wowhead.com/forever/guide/classes/mage/frost/stat-priority-pve-dps)
- Le guide BiS vise « the highest value hit items (up to 17% with talents) ». Un lecteur note que la liste BiS n'apporte qu'environ 5 % de toucher sur l'équipement, soit 11 % avec les talents et 6 % sous le cap, sauf pendant les 20 s d'Eye of the Beast. — [Wowhead Frost BiS + commentaires](https://www.wowhead.com/forever/guide/classes/mage/frost/bis-gear)
- Eye of the Beast : +1 % crit des sorts en passif ; à l'activation, +7 % de toucher des sorts pendant 20 s (5 min de recharge). — [Wowhead item 13968](https://www.wowhead.com/forever/item=13968)
- Pour Fire, Eye of the Beast « helps… so that you can undercap somewhat… but still be hit capped during your cooldown phases ». — [Wowhead Fire BiS](https://www.wowhead.com/forever/guide/classes/mage/fire/bis-gear)
- Le bonus 2 pièces du T1 Manaflare donne +1 % toucher. — [Wowhead item 280455](https://www.wowhead.com/forever/item=280455)

### Inferences
- Lecture cohérente : il faut environ **11 % de toucher sur l'équipement** pour Frost et Fire (17 % moins 6 % de talents), et environ 12 % pour les sorts Arcane (17 % moins 5 %). La formule « until 11-12% » de Wowhead désigne donc probablement le toucher venant de l'équipement.
- Tant que le cap n'est pas atteint, le toucher reste la stat prioritaire. Les pièces à 1 % de toucher (Arcanoweave, Channeler's, Webwoven Sash, Wildweave Pants, T1) prennent alors de la valeur.

### Gaps
- Pas de sim publique fiable à 60 au 10/12. Les commentaires Wowhead jugent les sims « a mess ».
- Le cap précis (16 % ou 17 %) et le comportement de la pénétration des sorts en Givre restent à confirmer en jeu.
