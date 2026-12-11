# 07 — Donjons de niveau 60 : boss, ordre, plans et butin pour le mage (WoW Forever)

Recherche faite le 11/12/2026 (client Forever 1.60.1). Personnage visé : mage Arcanes/Feu niveau 60, tissu, qui cherche puissance des sorts (PS), Intelligence, toucher et critique.

Fichier de données lisible par machine : `/tmp/claude-0/s/233639358346/scratchpad/dj/bosses.json` (même contenu que ce fichier ; clés `lbrs`, `ubrs`, `scholomance`, `strat_live`, `strat_undead`, `dm_east`, `dm_west`, `dm_north`, `blackmaw`, `shapers_terrace`).

## Méthode et fiabilité

- **ID et noms FR des PNJ** : API d'infobulles Wowhead Forever (`nether.wowhead.com/forever/tooltip/npc/<ID>?locale=2`), consultée le 11/12/2026. Chaque ID du tableau a été vérifié : il renvoie le bon nom et la bonne zone Forever (1583 = Pic de Rochenoire, 2057 = Scholomance, 2017 = Stratholme, 2557 = Hache-Tripes, 16554 = Repaire des Noiregueules, 16667 = Terrasse du Façonneur). Les ID des nouveaux PNJ ont été trouvés en balayant des plages d'ID avec cette API.
- **Butin, stats et taux** : infobulles d'objets Wowhead Forever (`nether.wowhead.com/forever/tooltip/item/<ID>?locale=0` et `locale=2`). L'infobulle donne « Dépouillé sur » et « Chance de butin ». Les stats affichées sont celles de **Forever** : elles diffèrent souvent de Classic (exemples : Witchblade +72 PS, Kayser's Boots of Precision +4 PS seulement, pièces Ironweave sans PS individuelle).
- **Liste des objets par boss** : table de butin Forever de wowtbc.gg (données JSON de la page, consultées le 11/12/2026), recoupée avec les infobulles et en complément un balayage des ID 276000-277300, 279850-280150 et 287000-287100 (nouveaux objets Forever).
- **Ordre des rencontres** : Dungeon Journal Wowhead Forever (pages `/forever/dungeon-journal/...`, lues avec WebFetch) pour les donjons classiques ; guides Warcraft Tavern (Blackmaw Hold, Shaper's Terrace, mis à jour en octobre-décembre 2026) et warcraft.wiki.gg pour les nouveaux donjons.
- **Plans et accès** : pour les donjons classiques, la géographie vient de warcraft.wiki.gg (champs « location ») et de la connaissance de Classic. **Elle n'a pas été vérifiée en jeu dans Forever.** JudgeHype précise lui aussi que pour les donjons de haut niveau « on se base sur Vanilla, mais ça reste à confirmer ».
- **Noms FR des objets** : beaucoup d'objets s'affichent encore en anglais entre crochets dans l'infobulle FR (ex. « [Spellweaver's Turban] ») : objet pas encore traduit ou pas encore « découvert » dans la base Forever. Les noms de zones internes (« Grotte purulente », « Fourré de Muflos »…) des nouveaux donjons sont des traductions de travail, pas des noms officiels.
- **Images** : les pages www.wowhead.com sont lisibles avec WebFetch, mais la galerie de captures et le visualiseur 3D sont chargés en JavaScript. Aucune URL `wow.zamimg.com/uploads/screenshots/...` n'a pu être récupérée (testé sur les pages PNJ de Drakkisath et d'Omokk, Forever et Classic). Les images listées viennent de warcraft.wiki.gg (image principale de la page du PNJ ; certaines sont des illustrations Hearthstone ou d'extensions ultérieures, signalées par « HS », « Legion », « Broken Shore » dans le nom de fichier) et de Warcraft Tavern pour les nouveaux donjons. Les URL n'ont pas été téléchargées.

### Légende des colonnes

- **Réaux** : nombre de « Réaux de Terremine ternis » attendus par jour. 3 = dernier boss, 1 = boss, 0 = rare ou mini-boss. **« ? »** = incertain. Règle utilisée : une rencontre du Dungeon Journal Wowhead (ou de la liste de boss Tavern pour les nouveaux donjons) compte comme boss ; un « Élite rare », un PNJ invoqué hors journal ou un PNJ de quête compte comme mini-boss. Le guide Wowhead des Réaux (mis à jour le 26/11/2026) ne donne pas de liste par boss : cette répartition est une **inférence**.
- **Chance** : taux de butin de l'infobulle Wowhead Forever (échantillon des joueurs, au 11/12/2026). « — » = pas de taux (plusieurs sources, coffre, ou butin pas encore relevé).
- **Remarque** « déjà possédé » / « déjà dans la liste cible » : renvoie à la liste fournie (Witchblade, Masque de Brume-funeste, Obsidian Bauble, Robes of the Royal Crown, Spritecaster Cape possédés).

## Synthèse pour le mage

### Corrections à la liste de départ

1. **Maître-chien Grebmar n'est pas dans LBRS** : le PNJ 9319 est dans les Profondeurs de Rochenoire (zone 1584). Spritecaster Cape (11623) tombe donc dans BRD (25,1 %).
2. **Libram de focalisation (18333)** : ce n'est pas un objet de la bibliothèque. En Classic, c'est un butin aléatoire des monstres de Hache-Tripes, à rendre à l'Athenaeum de Hache-Tripes Ouest. L'infobulle Forever ne mentionne aucun lien (objet échangeable) et aucune source : **non vérifié** dans Forever.
3. **Burial Shawl (18681)** : l'infobulle n'indique aucun boss. wowtbc.gg la classe dans le trash de Scholomance. « N'importe quel boss » n'est pas confirmé.
4. **Staff of Sorrow (280082)** : Broie-du-noir (Mopes) est un **rare** qui n'apparaît que parfois après Diablaan. Quand il est là, le bâton tombe à 60,3 %.
5. **Kayser's Boots of Precision (22231)** : dans Forever, +18 Int, +11 End, +1 % toucher et seulement **+4 PS**. Dragonrider Boots (Rend, UBRS, +18 PS +16 Int, 17,9 %) donnent plus de dégâts si le toucher n'est pas prioritaire.
6. **Ironweave Battlesuit** (Halycon, Mor Grayhoof, La Bête, Valthalak, Kormok, Isalien, Jarien/Sothos) : les pièces n'ont plus (ou presque plus) de PS ; il faut 5 pièces pour +23 PS. À ignorer sauf collection complète.
7. **Ezra Grimm** (Stratholme vivant) est le PNJ 11058, l'ancien Fras Siabi, avec un butin Forever neuf.

### Objets meilleurs ou manquants repérés (par emplacement)

- **Torse** : **Robe of Everlasting Night** (18385, Immol'thar, Hache-Tripes Ouest) : +27 PS, +13 Int, 17,6 %. C'est plus de PS que Robes of the Royal Crown (+18 PS) et que Robes of Dark Summons (+21 PS, mais +1,8 % toucher). Autres : Alanna's Embrace (13314, Ras, +23 PS +20 Int, 2,1 %) ; Luxurious Smoking Jacket (276394, Ezra Grimm, +17 PS +18 Int, 28,3 %, nouveau Forever) ; Shaper's Robe (287037, lié quand équipé, +18 PS +15 Int, +26 PS contre les bêtes : source non indiquée dans l'infobulle, le nom évoque la Terrasse du Façonneur, non vérifié).
- **Taille** : **Oddly Magical Belt** (18475, coffre du tribut de Hache-Tripes Nord) : +16 PS. Clutch of Andros (13956, Kirtonos) : +19 Int, +1 % toucher. Deeproar Cord (280011, Titanosaure) : +12 Int, +1 % crit, 51 %.
- **Pieds** : Dragonrider Boots (18102, Rend) ; Fire Striders (13369, Balnazzar, +29 Feu, sans taux) pour une spé Feu.
- **Jambes** : Skyshroud Leggings (+30 PS) restent les meilleures. Alternatives : Threadbare Trousers (18346, Tsu'zee, rare de Hache-Tripes Ouest : +23 PS et +23 PS contre les morts-vivants, 38,4 %) ; Leggings of Curation (280025, Nanaya, +22 PS, 7 mp5) ; Trousers of the Ebon Giant (280066, Béhémoth noiregueule, +21 PS, 32,1 %).
- **Tête** : Spellweaver's Turban (+33 PS +1 % toucher) reste le meilleur. Alternatives : Crimson Felt Hat (+30 PS) ; Starfire Tiara (12604, Jed Runewatcher, rare UBRS : +37 Arcanes, 30,9 %) pour une spé Arcanes ; Cowl of Dark Ambition (+21 PS +16 Int).
- **Épaules** (aucune dans la liste) : Burial Shawl (+20 PS +16 Int) ; **Thuzadin Mantle** (22412, Baron Rivendare : +15 PS +18 Int, 18,2 %) ; Soulstealer Mantle (13374, Ramstein : +22 Int +1 % toucher).
- **Anneaux** : Rune Band of Wizardry (+13 PS +1 % toucher). En plus : **Don Mauricio's Band of Domination** (22433, Gandling : +11 PS +1 % crit, 12,7 %) ; Band of the Damned (276073, Vectus : +15 PS +11 Int, 4,4 %, nouveau Forever) ; Seal of Rivendare (13345 : +17 Int +8 PS) ; Ring of Demonic Guile (18314, Alzzin : +10 Int +1 % toucher) ; Venomvessel Ring (280015, Crête-venin : +1,1 % toucher).
- **Arme** : Witchblade (+72 PS) + Tome of the Lost (+18 PS) = 90 PS et 15 Int. Les bâtons équivalents : Lord Valthalak's Staff of Command (22335 : +72 PS +21 Int +1 % toucher, 24,6 %), Rod of the Ogre Magi (18534, tribut : +72 PS +20 Int +1 % crit), Stoneflower Staff (18353, Tendris : +70 PS +24 Int +1 % crit, 23 %), Nanaya's Control Spire (280023 : +72 PS +19 Int, 31 %), Trindlehaven Staff (13161, Wyrmthalak : +70 PS +25 Int, 15,8 %), Headmaster's Charge (13937, Gandling : +90 PS, 1,9 %). Un bâton fait perdre ~15-18 PS face à dague + main gauche, mais peut apporter 1 % de toucher ou de crit. Armes à une main à 72 PS : Mind Carver (18396, Tortheldrin, 19,8 %), Blade of Necromancy (22332, Kormok). **Grove Subjugator's Blade** (287034, lié quand équipé, trash du Repaire des Noiregueules) : dague +68 PS +1 % crit −10 Esprit.
- **Cou** : Nacreous Shell Necklace reste bien. Alternatives : Demon Worshipper's Necklace (287035, lié quand équipé, trash du Repaire : +13 Int +11 PS) ; Emberfury Talisman (12929, Prophète ardent : +6 PS +1 % crit) ; Star of Mystaria (12103, Stratholme : +1,3 % toucher).
- **Dos** : Amplifying Cloak (18350, Kalendris : +15 PS) ≈ Spritecaster Cape ; Regal Direhorn Drape (280045 : +12 PS).
- **Bijoux** : Draconic Infused Emblem et Eye of the Beast (déjà listés) ; Briarwood Reed (12930, Jed, +15 PS, 34,1 %) ; Smolderweb's Eye (13213, Matriarche Couveuse, LBRS : +1 % toucher, 25 %).
- **Baguette** : Bonecreeper Stylus (+11 PS +5 Int) ; Ritssyn's Wand of Bad Mojo (22408, Rivendare : +11 PS, 17,3 %) équivalente.
- **Main gauche** : Tome of the Lost reste le meilleur ; Skull of Burning Shadows (13524, Maleki : +1 % toucher seulement).

### Toucher et critique « génériques »

Dans Forever, les infobulles disent « augmente vos chances de toucher de X % » sans préciser « avec les sorts ». Neltharion's Tear (19379), qui avait du toucher des sorts en Classic, affiche aussi « Improves your chance to hit by 2.0% ». **Inférence** : Forever a unifié le toucher et le critique, qui comptent donc pour les sorts. Eye of the Beast garde l'ancien texte « Critical Strike with Spells ». À confirmer en jeu (feuille de personnage).

### Points non vérifiés

- ID de PNJ non trouvés : Titanosaure, Izha'Rel (Terrasse du Façonneur), Matriarche tissetunnel, Vagabond frôlelune, Gortek l'apprenti, Sabella Sans-Regard (Repaire des Noiregueules). Les noms FR de ces rares viennent du champ « Dépouillé sur » des infobulles FR de leur butin.
- Réaux par boss : inférence (voir légende).
- Géographie et accès des donjons classiques : Classic, non revérifiés dans Forever.
- Balzaphon et Seigneur Noirbois (boss de l'invasion du Fléau) existent dans la base Forever et Chains of the Lich (23125) a un taux de 27,8 %, mais leurs autres objets sont introuvables. Probablement absents en jeu : exclus des tableaux. Même chose pour Revanchion (Hache-Tripes, objets introuvables).
- Les taux de butin sont des échantillons de joueurs : ils peuvent bouger, surtout pour les nouveaux donjons (environ 1 mois de données).


## 1. Pic de Rochenoire inférieur (Lower Blackrock Spire) — niveau 55-60

Clé JSON : `lbrs`

**Schéma (ordre de passage)** : Entrée (porte d'UBRS + Infiltrateur) → Cité de Hordemar [rares Pierre-du-pic] → **OMOKK** → Tazz'Alor : (Vosh'gajin) → **VOONE** (+ Mor Grayhoof invoqué) → Toile grouillante : Matriarche (+ Croc cristallin) → Mok'Doom : (Urok, invoqué) → Réserve : **ZIGRIS** → Antre : **HALYCON** → Gizrul → **WYRMTHALAK** (fin)

**Plan détaillé** : Entrée par le Mont Rochenoire (portail du Pic). Salle d'entrée avec escalier : la porte d'UBRS (Sceau de l'Ascension) est en haut de ce premier escalier ; l'Infiltrateur du Bouclier balafré (quête du Sceau) est à côté. On descend ensuite dans la Cité de Hordemar (orcs Pierre-du-pic, rares Boucher/Seigneur de guerre/Seigneur magus Pierre-du-pic) ; Omokk est au bout, en haut de la rampe des ogres. Embranchement vers Tazz'Alor (trolls) : Vosh'gajin dans une salle latérale, Voone au sommet des échafaudages (Mor Grayhoof s'invoque dans cette zone, T0.5). Puis tunnels de la Toile grouillante (araignées) : Matriarche Couveuse, rare Croc cristallin. Rampe de Mok'Doom : tas de tributs d'Urok (Tête d'Omokk + Pique grossière -> Urok). Salles de destruction / Réserve : Intendant Zigris. Antre d'Halycon (worgs) : Halycon puis Gizrul. Fin : Seigneur Wyrmthalak sur la plate-forme qui surplombe la Salle de Flèchedragon. Pas de clé. Route mage courte : Omokk -> Voone -> (Matriarche, sur le chemin) -> Zigris -> Halycon -> Wyrmthalak.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire.jpg?88397f> ; <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire1.jpg?7f8e14> ; <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire2.jpg?ab6c1e> ; <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire3.jpg?2d75b8> ; <https://warcraft.wiki.gg/images/Lower_Blackrock_Spire_bosses.jpg?342f41>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [10299](https://www.wowhead.com/forever/npc=10299) | Infiltrateur du Bouclier balafré | Scarshield Infiltrator | Entrée | 0 ? | oui | PNJ de quête (pas un boss) près de la porte d'UBRS, en haut du premier escalier : donne la suite du Sceau de l'Ascension. |
| 2 | [9219](https://www.wowhead.com/forever/npc=9219) | Boucher Pierre-du-pic | Spirestone Butcher | Cité de Hordemar | 0 | oui | Rare, apparition aléatoire dans la Cité de Hordemar. |
| 3 | [9218](https://www.wowhead.com/forever/npc=9218) | Seigneur de guerre Pierre-du-pic | Spirestone Battle Lord | Cité de Hordemar | 0 | oui | Rare, apparition aléatoire dans la Cité de Hordemar. |
| 4 | [9217](https://www.wowhead.com/forever/npc=9217) | Seigneur magus Pierre-du-pic | Spirestone Lord Magus | Mok'Doom / Hordemar | 0 | oui | Rare (absent du Dungeon Journal Forever mais présent dans les tables de butin). |
| 5 | [9196](https://www.wowhead.com/forever/npc=9196) | Généralissime Omokk | Highlord Omokk | Cité de Hordemar | 1 | non | Au bout de la Cité de Hordemar, en haut de la rampe des ogres. Donne la Gemme de Pierre-du-pic et la Tête d'Omokk (pour Urok). |
| 6 | [9236](https://www.wowhead.com/forever/npc=9236) | Chasseresse des ombres Vosh'gajin | Shadow Hunter Vosh'gajin | Tazz'Alor | 1 | oui | Salle latérale de Tazz'Alor ; évitable si on va droit à Voone. |
| 7 | [9237](https://www.wowhead.com/forever/npc=9237) | Maître de guerre Voone | War Master Voone | Tazz'Alor | 1 | non | Sommet des échafaudages de Tazz'Alor. Donne la Gemme de Smolderthorn. |
| 8 | [16080](https://www.wowhead.com/forever/npc=16080) | Mor Grayhoof | Mor Grayhoof | Tazz'Alor (zone de Voone) | 1 ? | oui | Invoqué avec le Brasero d'appel (quête T0.5 « Trois rois de flamme » / Brazier of Beckoning). Optionnel. Emplacement exact non vérifié dans Forever. |
| 9 | [10596](https://www.wowhead.com/forever/npc=10596) | Matriarche Couveuse | Mother Smolderweb | Tunnels de la Toile grouillante | 1 | non | Dans les tunnels des araignées, sur le chemin. |
| 10 | [10376](https://www.wowhead.com/forever/npc=10376) | Croc cristallin | Crystal Fang | Tunnels de la Toile grouillante | 0 | oui | Rare, araignée furtive dans les tunnels. |
| 11 | [10584](https://www.wowhead.com/forever/npc=10584) | Urok Hurleruine | Urok Doomhowl | Mok'Doom | 0 ? | oui | Invoqué : planter la Tête d'Omokk sur la Pique grossière (râtelier, mur est de la Cité de Hordemar haute) dans le tas de tributs. Classé « Élite rare » dans Forever : Réal incertain. |
| 12 | [9718](https://www.wowhead.com/forever/npc=9718) | Ghok Bashguud | Ghok Bashguud | Salles de destruction | 0 | oui | Rare, près de la zone de Zigris. |
| 13 | [9596](https://www.wowhead.com/forever/npc=9596) | Bannok Grimaxe | Bannok Grimaxe | Cité de Hordemar | 0 | oui | Rare. |
| 14 | [10263](https://www.wowhead.com/forever/npc=10263) | Gangregarde ardent | Burning Felguard | Cité de Hordemar | 0 | oui | Rare, invoqué parfois par les invocateurs Bloodaxe. |
| 15 | [9736](https://www.wowhead.com/forever/npc=9736) | Intendant Zigris | Quartermaster Zigris | Réserve (Salles de destruction) | 1 | non | Dans la réserve, après la rampe de Mok'Doom. |
| 16 | [10220](https://www.wowhead.com/forever/npc=10220) | Halycon | Halycon | Antre d'Halycon | 1 | non | Antre des worgs ; Gizrul apparaît après sa mort. |
| 17 | [10268](https://www.wowhead.com/forever/npc=10268) | Gizrul l'esclavagiste | Gizrul the Slavener | Antre d'Halycon | 1 | non | Arrive en courant après la mort d'Halycon. |
| 18 | [9568](https://www.wowhead.com/forever/npc=9568) | Seigneur Wyrmthalak | Overlord Wyrmthalak | Salle de Flèchedragon (surplomb) | 3 | non | Dernier boss (3 Réaux). Plate-forme au bout du donjon. Donne la Gemme de Bloodaxe et parfois les Ordres du général Drakkisath. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Seigneur magus Pierre-du-pic | [Ogreseer Tower Boots](https://www.wowhead.com/forever/item=13282) (13282) | [Ogreseer Tower Boots] | Pieds (tissu) | +13 Int, +13 Esp, soins +26 / dégâts +9 | 30.3 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Généralissime Omokk | [Skyshroud Leggings](https://www.wowhead.com/forever/item=13170) (13170) | [Skyshroud Leggings] | Jambes (tissu) | +12 Int, +11 End, +30 PS | 14.5 % | déjà dans la liste cible |
| Généralissime Omokk | [Gemstone of Spirestone](https://www.wowhead.com/forever/item=12336) (12336) | Gemme de Pierre-du-pic | ? | — | 31.7 % | objet de quête / clé |
| Maître de guerre Voone | [Kayser's Boots of Precision](https://www.wowhead.com/forever/item=22231) (22231) | [Kayser's Boots of Precision] | Pieds (tissu) | +18 Int, +11 End, +4 PS, +1.0% toucher | 16.2 % | déjà dans la liste cible |
| Maître de guerre Voone | [Gemstone of Smolderthorn](https://www.wowhead.com/forever/item=12335) (12335) | Gemme de Smolderthorn | ? | — | 32.8 % | objet de quête / clé |
| Mor Grayhoof | [Ironweave Belt](https://www.wowhead.com/forever/item=22306) (22306) | [Ironweave Belt] | Taille (tissu) | +11 Int, +17 End, pénétration 3, set « Ironweave Battlesuit » | 18.4 % | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |
| Matriarche Couveuse | [Smolderweb's Eye](https://www.wowhead.com/forever/item=13213) (13213) | [Smolderweb's Eye] | Bijou | +1.0% toucher | 25.0 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Croc cristallin | [Sunderseer Mantle](https://www.wowhead.com/forever/item=13185) (13185) | [Sunderseer Mantle] | Épaules (tissu) | +17 Int, +4 End, +11 Esp, +8 PS, pénétration 3 | 31.7 % |  |
| Intendant Zigris | [Hands of Power](https://www.wowhead.com/forever/item=13253) (13253) | [Hands of Power] | Mains (tissu) | +9 Int, +8 Esp, +23 PS | 10.2 % | déjà dans la liste cible |
| Halycon | [Ironweave Bracers](https://www.wowhead.com/forever/item=22313) (22313) | [Ironweave Bracers] | Poignets (tissu) | +8 Int, +14 End, +0.5% toucher, set « Ironweave Battlesuit » | 21.9 % | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |
| Seigneur Wyrmthalak | [Trindlehaven Staff](https://www.wowhead.com/forever/item=13161) (13161) | [Trindlehaven Staff] | Deux mains (bâton) | +25 Int, +12 End, +70 PS, 6 mp5 | 15.8 % |  |
| Seigneur Wyrmthalak | [Gemstone of Bloodaxe](https://www.wowhead.com/forever/item=12337) (12337) | Gemme de Bloodaxe | ? | — | 36.6 % | objet de quête / clé |
| Seigneur Wyrmthalak | [General Drakkisath's Command](https://www.wowhead.com/forever/item=12780) (12780) | Ordres du général Drakkisath | ? | — | 6.8 % | objet de quête / clé |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Devout Belt](https://www.wowhead.com/forever/item=16696) (16696) — Taille (tissu) — +20 Int, +4 End, +9 Esp, soins +11 / dégâts +4, set « Vestments of the Devout », LqE — objet de soigneur : seule la partie « dégâts » compte pour un mage

**Récompenses de quête liées au donjon** :

- [Astoria Robes](https://www.wowhead.com/forever/item=15824) (15824) — quête « Put Her Down » — Torse (tissu) — +20 Int, +10 Esp, +10 PS

### Images des boss

- Boucher Pierre-du-pic : <https://warcraft.wiki.gg/images/Spirestone_Butcher.jpg?214b41>
- Seigneur de guerre Pierre-du-pic : <https://warcraft.wiki.gg/images/Spirestone_Battle_Lord.jpg?9f1909>
- Seigneur magus Pierre-du-pic : <https://warcraft.wiki.gg/images/Spirestone_Lord_Magus.jpg?52e005>
- Généralissime Omokk : <https://warcraft.wiki.gg/images/Highlord_Omokk_HS.jpg?2e4eb2>
- Chasseresse des ombres Vosh'gajin : <https://warcraft.wiki.gg/images/Shadow_Hunter_Vosh%27gajin.jpg?3bac1e>
- Maître de guerre Voone : <https://warcraft.wiki.gg/images/Voone_Mercenaries_2.jpg?a71025>
- Mor Grayhoof : <https://warcraft.wiki.gg/images/Mor_Grayhoof.jpg?c228d6>
- Matriarche Couveuse : <https://warcraft.wiki.gg/images/Mother_Smolderweb.jpg?48275a>
- Croc cristallin : <https://warcraft.wiki.gg/images/Crystal_Fang.jpg?84f528>
- Urok Hurleruine : <https://warcraft.wiki.gg/images/Urok_Doomhowl.jpg?98be6c>
- Ghok Bashguud : <https://warcraft.wiki.gg/images/Ghok_Bashguud.jpg?5c6a6b>
- Bannok Grimaxe : <https://warcraft.wiki.gg/images/Bannok_Grimaxe.jpg?1becd3>
- Gangregarde ardent : <https://warcraft.wiki.gg/images/Burning_Felguard.jpg?19d65b>
- Intendant Zigris : <https://warcraft.wiki.gg/images/Zigris.jpg?5854ee>
- Halycon : <https://warcraft.wiki.gg/images/Halycon.jpg?d24cad>
- Gizrul l'esclavagiste : <https://warcraft.wiki.gg/images/Gizrul_the_Slavener.jpg?26afda>
- Seigneur Wyrmthalak : <https://warcraft.wiki.gg/images/Wyrmthalak.jpg?30faf5>
- Sans image : Infiltrateur du Bouclier balafré.

## 2. Pic de Rochenoire supérieur (Upper Blackrock Spire) — niveau 55-60 (58-60 conseillé)

Clé JSON : `ubrs`

**Schéma (ordre de passage)** : Porte (Sceau) → Salle de Flèchedragon (runes) → **PROPHÈTE ARDENT** → Colonie : (Solakar, événement) → Salle de Blackhand : Goraluk, (Jed) → Stade : **REND + GYTH** → Fournaise : **LA BÊTE** (+ **VALTHALAK** invoqué) → pont → **DRAKKISATH** (fin)

**Plan détaillé** : Accès par la porte en haut du premier escalier de LBRS : un membre du groupe doit avoir le Sceau de l'Ascension. Salle de Flèchedragon (runes : tuer les packs près de chaque rune pour ouvrir la porte) -> Salle de la Liaison : Pyrogarde Prophète ardent (attaquer les Incarcérateurs ; sa mort ouvre la suite) -> la Colonie (Rookery) : Solakar optionnel (événement du Père des flammes) -> Salle de Blackhand : Goraluk à la forge, Jed Runewatcher (rare) -> Stade de Rochenoire : événement Rend + Gyth (vagues) -> la Fournaise : La Bête (Valthalak s'invoque ici, T0.5) -> pont -> Trône de la Flèche : Général Drakkisath (2 gardes chromatiques). Classic : la mort de Rend ouvre l'accès à la Bête (à confirmer dans Forever). Route mage : Prophète ardent -> (Goraluk) -> Rend -> La Bête -> Drakkisath.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire-old3.jpg?7b937f> ; <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire-old4.jpg?5d9544> ; <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire-old5.jpg?9ed42d> ; <https://warcraft.wiki.gg/images/WorldMap-BlackrockSpire6.jpg?145172> ; <https://warcraft.wiki.gg/images/UBRS_Bosses.jpg?8e385a>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [9816](https://www.wowhead.com/forever/npc=9816) | Pyrogarde Prophète ardent | Pyroguard Emberseer | Salle de la Liaison | 1 | non | Après la Salle de Flèchedragon (runes). S'active quand on attaque les Incarcérateurs. |
| 2 | [10264](https://www.wowhead.com/forever/npc=10264) | Solakar Voluteflamme | Solakar Flamewreath | La Colonie (Rookery) | 1 | oui | Optionnel : prendre le Père des flammes dans la Colonie, tenir les vagues de dragonnets, puis Solakar. |
| 3 | [10899](https://www.wowhead.com/forever/npc=10899) | Goraluk Anvilcrack | Goraluk Anvilcrack | Salle de Blackhand (forge) | 1 | oui | Forge dans la Salle de Blackhand ; souvent tué en passant. |
| 4 | [10509](https://www.wowhead.com/forever/npc=10509) | Jed Runewatcher | Jed Runewatcher | Salle de Blackhand | 0 | oui | Rare, n'apparaît pas à chaque fois. |
| 5 | [10429](https://www.wowhead.com/forever/npc=10429) | Chef de guerre Rend Blackhand | Warchief Rend Blackhand | Stade de Rochenoire | 1 | non | Événement du stade (vagues), puis Rend descend avec Gyth. |
| 6 | [10339](https://www.wowhead.com/forever/npc=10339) | Gyth | Gyth | Stade de Rochenoire | 1 | non | Monture de Rend, combattue au même moment. |
| 7 | [10430](https://www.wowhead.com/forever/npc=10430) | La Bête | The Beast | La Fournaise | 1 | non | Salle de la Fournaise, après le stade. |
| 8 | [16042](https://www.wowhead.com/forever/npc=16042) | Seigneur Valthalak | Lord Valthalak | La Fournaise | 0 ? | oui | Invoqué dans la Fournaise avec le Brasero d'appel (dernière étape T0.5). Non listé dans le Dungeon Journal Forever, mais son butin est bien en base (taux de 22-25 %). |
| 9 | [10363](https://www.wowhead.com/forever/npc=10363) | Général Drakkisath | General Drakkisath | Trône de la Flèche | 3 | non | Dernier boss (3 Réaux), au-delà du pont après la Bête. Quête « La fin du général Drakkisath » -> Eye of the Beast. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Pyrogarde Prophète ardent | [Flaming Band](https://www.wowhead.com/forever/item=12926) (12926) | [Flaming Band] | Doigt | +24 Feu | 19.2 % |  |
| Pyrogarde Prophète ardent | [Emberfury Talisman](https://www.wowhead.com/forever/item=12929) (12929) | [Emberfury Talisman] | Cou | +8 End, +6 PS, +1.0% crit | 19.5 % |  |
| Solakar Voluteflamme | [Dustfeather Sash](https://www.wowhead.com/forever/item=12589) (12589) | [Dustfeather Sash] | Taille (tissu) | +17 Int, +10 End, +9 PS, pénétration 3 | 17.7 % |  |
| Solakar Voluteflamme | [Devout Mantle](https://www.wowhead.com/forever/item=16695) (16695) | Mantelet de dévot | Épaules (tissu) | +21 Int, +4 End, +9 Esp, soins +11 / dégâts +4, set « Vestments of the Devout » | 18.5 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Jed Runewatcher | [Starfire Tiara](https://www.wowhead.com/forever/item=12604) (12604) | [Starfire Tiara] | Tête (tissu) | +10 Int, +10 Esp, +37 Arcanes | 30.9 % |  |
| Jed Runewatcher | [Briarwood Reed](https://www.wowhead.com/forever/item=12930) (12930) | [Briarwood Reed] | Bijou | +15 PS | 34.1 % |  |
| Chef de guerre Rend Blackhand | [Dragonrider Boots](https://www.wowhead.com/forever/item=18102) (18102) | [Dragonrider Boots] | Pieds (tissu) | +16 Int, +5 End, +18 PS | 17.9 % |  |
| Chef de guerre Rend Blackhand | [Faith Healer's Boots](https://www.wowhead.com/forever/item=22247) (22247) | [Faith Healer's Boots] | Pieds (tissu) | +12 Int, +10 End, +12 Esp, soins +24 / dégâts +8 | 16.4 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Chef de guerre Rend Blackhand | [Band of Rumination](https://www.wowhead.com/forever/item=18103) (18103) | [Band of Rumination] | Doigt | +1.0% crit, 5 mp5 | 15.8 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Gyth | [Dragonskin Cowl](https://www.wowhead.com/forever/item=22225) (22225) | [Dragonskin Cowl] | Tête (tissu) | +15 Int, +12 End, +18 PS | 19.3 % |  |
| La Bête | [Spiritshroud Leggings](https://www.wowhead.com/forever/item=12965) (12965) | [Spiritshroud Leggings] | Jambes (tissu) | +16 Int, +13 End, +16 Esp, +19 PS | 18.9 % |  |
| La Bête | [Ironweave Boots](https://www.wowhead.com/forever/item=22311) (22311) | [Ironweave Boots] | Pieds (tissu) | +11 Int, +17 End, +1.0% toucher, set « Ironweave Battlesuit » | 19.4 % | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |
| Seigneur Valthalak | [Lord Valthalak's Staff of Command](https://www.wowhead.com/forever/item=22335) (22335) | [Lord Valthalak's Staff of Command] | Deux mains (bâton) | +21 Int, +21 End, +72 PS, +1.0% toucher | 24.6 % |  |
| Seigneur Valthalak | [Rune Band of Wizardry](https://www.wowhead.com/forever/item=22339) (22339) | [Rune Band of Wizardry] | Doigt | +7 End, +13 PS, +1.0% toucher | 24.1 % | déjà dans la liste cible |
| Seigneur Valthalak | [Ironweave Cowl](https://www.wowhead.com/forever/item=22302) (22302) | [Ironweave Cowl] | Tête (tissu) | +15 Int, +24 End, +11 PS, set « Ironweave Battlesuit » | 22.4 % | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |
| Général Drakkisath | [Spellweaver's Turban](https://www.wowhead.com/forever/item=22267) (22267) | [Spellweaver's Turban] | Tête (tissu) | +13 Esp, +33 PS, +1.0% toucher | 22.7 % | déjà dans la liste cible |
| Général Drakkisath | [Magister's Robes](https://www.wowhead.com/forever/item=16688) (16688) | Robe de magistère | Torse (tissu) | +28 Int, +9 End, +8 Esp, +12 PS, set « Magister's Regalia » | 10.4 % | déjà dans la liste cible |
| Général Drakkisath | [Tome of the Lost](https://www.wowhead.com/forever/item=22253) (22253) | [Tome of the Lost] | Main gauche (tenu) | +7 Int, +8 End, +18 PS | 23.1 % | déjà dans la liste cible |
| Général Drakkisath | [Devout Robe](https://www.wowhead.com/forever/item=16690) (16690) | Robe de dévot | Torse (tissu) | +24 Int, +13 End, +15 Esp, soins +20 / dégâts +7, set « Vestments of the Devout » | 10.3 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Devout Belt](https://www.wowhead.com/forever/item=16696) (16696) — Taille (tissu) — +20 Int, +4 End, +9 Esp, soins +11 / dégâts +4, set « Vestments of the Devout », LqE — objet de soigneur : seule la partie « dégâts » compte pour un mage

### Images des boss

- Pyrogarde Prophète ardent : <https://warcraft.wiki.gg/images/Pyroguard.JPG?afaae7>
- Solakar Voluteflamme : <https://warcraft.wiki.gg/images/Solakar_Flamewreath.jpg?975c4b>
- Goraluk Anvilcrack : <https://warcraft.wiki.gg/images/Goraluk_Anvilcrack.jpg?487337>
- Jed Runewatcher : <https://warcraft.wiki.gg/images/Jed_Runewatcher.jpg?5871e2>
- Chef de guerre Rend Blackhand : <https://warcraft.wiki.gg/images/Rend_Blackhand_hearthstone.jpg?1e9960>
- Gyth : <https://warcraft.wiki.gg/images/GythHS.JPG?f2df1c>
- La Bête : <https://warcraft.wiki.gg/images/The_Beast_HS.png?e3fb63>
- Seigneur Valthalak : <https://warcraft.wiki.gg/images/Lord_Valthalak.jpg?96596d>
- Général Drakkisath : <https://warcraft.wiki.gg/images/Drakkisath_HS.jpg?f4f402>

## 3. Scholomance (Scholomance) — niveau 58-60

Clé JSON : `scholomance`

**Schéma (ordre de passage)** : Porte (Clé squelette) → Salle d'invocation : (Régisseuse) → (Kirtonos) → Salle des illusions : Jandice → Grand ossuaire : Cliquettripes ; balcon : Marduk + Vectus → Laboratoire : Ras (+ **KORMOK** invoqué) → 6 salles (Malicia, Krastinov, Polkelt, Voracien, Alexei, Illucia) → **GANDLING** (fin)

**Plan détaillé** : Île de Caer Darrow (Maleterres de l'Ouest). Porte d'entrée : Clé squelette (suite de quêtes, Camp du Noroît / la Barricade). Hall d'entrée -> escalier -> Salle d'invocation (balcon) : Régisseuse sanglante puis Kirtonos (brasero + Sang des innocents) -> retour, Salle des illusions : Jandice Barov -> descente au Grand ossuaire : Cliquettripes (en bas), Marduk et Vectus dans la Salle d'observation (balcon) -> Laboratoire : Ras Murmegivre (Kormok s'invoque ici, T0.5) -> les six salles autour de la Salle des secrets : Malicia, Krastinov, Polkelt, Le Voracien, Alexei Barov, Illucia Barov (ordre libre) -> leur mort fait apparaître Gandling dans le Bureau du directeur. Chevalier de la mort Ravassombre : Grand ossuaire, quête paladin/chaman (Divination Scryer). Route mage : Kirtonos (optionnel) -> Jandice -> Cliquettripes -> Ras -> 6 salles -> Gandling.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-Scholomance1-old.jpg?ccaff7> ; <https://warcraft.wiki.gg/images/WorldMap-Scholomance2-old.jpg?281161> ; <https://warcraft.wiki.gg/images/WorldMap-Scholomance3-old.jpg?22b5a8> ; <https://warcraft.wiki.gg/images/WorldMap-Scholomance4-old.jpg?3b7bd5> ; <https://warcraft.wiki.gg/images/Scholomance_bosses.jpg?81182f>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [14861](https://www.wowhead.com/forever/npc=14861) | Régisseuse sanglante de Kirtonos | Blood Steward of Kirtonos | Salle d'invocation | 1 ? | oui | Sur le balcon de la Salle d'invocation, avant Kirtonos. Listée comme rencontre dans le Dungeon Journal Forever. |
| 2 | [10506](https://www.wowhead.com/forever/npc=10506) | Kirtonos le Héraut | Kirtonos the Herald | Salle d'invocation | 1 | oui | Invoqué au brasero du balcon avec le Sang des innocents (quête). |
| 3 | [10503](https://www.wowhead.com/forever/npc=10503) | Jandice Barov | Jandice Barov | Salle des illusions | 1 | non | Salle des illusions (images miroir). |
| 4 | [11622](https://www.wowhead.com/forever/npc=11622) | Cliquettripes | Rattlegore | Grand ossuaire | 1 | non | Au fond du Grand ossuaire (salle des os). |
| 5 | [10433](https://www.wowhead.com/forever/npc=10433) | Marduk Noirétang | Marduk Blackpool | Salle d'observation | 1 | non | Balcon de la Salle d'observation, avec Vectus. |
| 6 | [10432](https://www.wowhead.com/forever/npc=10432) | Vectus | Vectus | Salle d'observation | 1 | non | Avec Marduk et les étudiants. Nouveau butin Forever (Band of the Damned). |
| 7 | [14516](https://www.wowhead.com/forever/npc=14516) | Chevalier de la mort Ravassombre | Death Knight Darkreaver | Grand ossuaire | 0 ? | oui | Quête paladin/chaman (Divination Scryer) ; optionnel. |
| 8 | [10508](https://www.wowhead.com/forever/npc=10508) | Ras Murmegivre | Ras Frostwhisper | Laboratoire | 1 | non | Laboratoire, à l'étage inférieur. |
| 9 | [16118](https://www.wowhead.com/forever/npc=16118) | Kormok | Kormok | Laboratoire | 1 ? | oui | Invoqué dans la salle de Ras avec le Brasero d'appel (T0.5). |
| 10 | [10505](https://www.wowhead.com/forever/npc=10505) | Instructeur Malicia | Instructor Malicia | Salles autour de la Salle des secrets | 1 | non | Une des 6 salles qui débloquent Gandling. |
| 11 | [11261](https://www.wowhead.com/forever/npc=11261) | Docteur Theolen Krastinov | Doctor Theolen Krastinov | Sanctuaire du Boucher | 1 | non | Une des 6 salles. |
| 12 | [10901](https://www.wowhead.com/forever/npc=10901) | Gardien du savoir Polkelt | Lorekeeper Polkelt | Salle des secrets | 1 | non | Une des 6 salles. |
| 13 | [10507](https://www.wowhead.com/forever/npc=10507) | Le Voracien | The Ravenian | Salle des secrets | 1 | non | Une des 6 salles. |
| 14 | [10504](https://www.wowhead.com/forever/npc=10504) | Seigneur Alexei Barov | Lord Alexei Barov | Caveau de la famille Barov | 1 | non | Une des 6 salles. |
| 15 | [10502](https://www.wowhead.com/forever/npc=10502) | Dame Illucia Barov | Lady Illucia Barov | Caveau des ombres | 1 | non | Une des 6 salles. |
| 16 | [1853](https://www.wowhead.com/forever/npc=1853) | Sombre Maître Gandling | Darkmaster Gandling | Bureau du directeur | 3 | non | Dernier boss (3 Réaux) ; apparaît quand les 6 salles sont vidées. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Kirtonos le Héraut | [Clutch of Andros](https://www.wowhead.com/forever/item=13956) (13956) | [Clutch of Andros] | Taille (tissu) | +19 Int, +10 End, +1.0% toucher | 18.6 % |  |
| Jandice Barov | [Staff of Metanoia](https://www.wowhead.com/forever/item=22394) (22394) | [Staff of Metanoia] | Deux mains (bâton) | +15 Int, +15 End, +22 Esp, soins +135 / dégâts +45 | 12.4 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Jandice Barov | [Dreadmist Mantle](https://www.wowhead.com/forever/item=16701) (16701) | Mantelet de Brume-funeste | Épaules (tissu) | +15 Int, +14 End, +11 PS, set « Dreadmist Raiment » | 17.3 % |  |
| Vectus | [Band of the Damned](https://www.wowhead.com/forever/item=276073) (276073) | [Band of the Damned] | Doigt | +11 Int, +6 Esp, +15 PS | 4.4 % |  |
| Vectus | [Skullsmoke Pants](https://www.wowhead.com/forever/item=14577) (14577) | [Skullsmoke Pants] | Jambes (tissu) | +15 Int, +20 End, +1.0% crit | 2.9 % |  |
| Ras Murmegivre | [Alanna's Embrace](https://www.wowhead.com/forever/item=13314) (13314) | [Alanna's Embrace] | Torse (tissu) | +20 Int, +20 End, +23 PS, pénétration 5 | 2.1 % |  |
| Ras Murmegivre | [Magister's Mantle](https://www.wowhead.com/forever/item=16689) (16689) | Mantelet de magistère | Épaules (tissu) | +22 Int, +6 End, +8 PS, set « Magister's Regalia » | 17.3 % |  |
| Kormok | [Blade of Necromancy](https://www.wowhead.com/forever/item=22332) (22332) | [Blade of Necromancy] | Main droite (épée) | +72 PS | 18.3 % |  |
| Kormok | [Ironweave Pants](https://www.wowhead.com/forever/item=22303) (22303) | [Ironweave Pants] | Jambes (tissu) | +15 Int, +24 End, +1.0% toucher, set « Ironweave Battlesuit » | 21.1 % | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |
| Kormok | [Amalgam's Band](https://www.wowhead.com/forever/item=22326) (22326) | [Amalgam's Band] | Doigt | +6 Int, +5 End, +1.0% crit, 3 mp5 | 21.5 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Sombre Maître Gandling | [Headmaster's Charge](https://www.wowhead.com/forever/item=13937) (13937) | [Headmaster's Charge] | Deux mains (bâton) | +30 End, +20 Esp, +90 PS | 1.9 % |  |
| Sombre Maître Gandling | [Witchblade](https://www.wowhead.com/forever/item=13964) (13964) | [Witchblade] | Main droite (dague) | +8 Int, +72 PS, pénétration 4 | 12.0 % | déjà possédé |
| Sombre Maître Gandling | [Dreadmist Mask](https://www.wowhead.com/forever/item=16698) (16698) | Masque de Brume-funeste | Tête (tissu) | +23 Int, +15 End, +12 Esp, +14 PS, set « Dreadmist Raiment » | 10.0 % | déjà possédé |
| Sombre Maître Gandling | [Don Mauricio's Band of Domination](https://www.wowhead.com/forever/item=22433) (22433) | [Don Mauricio's Band of Domination] | Doigt | +10 End, +11 PS, +1.0% crit | 12.7 % |  |
| Sombre Maître Gandling | [Magister's Crown](https://www.wowhead.com/forever/item=16686) (16686) | Collerette de magistère | Tête (tissu) | +30 Int, +10 End, +11 PS, set « Magister's Regalia » | 9.6 % |  |
| Sombre Maître Gandling | [Devout Crown](https://www.wowhead.com/forever/item=16693) (16693) | Collerette de dévot | Tête (tissu) | +24 Int, +13 End, +15 Esp, soins +20 / dégâts +7, set « Vestments of the Devout » | 9.2 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Sombre Maître Gandling | [Bonecreeper Stylus](https://www.wowhead.com/forever/item=13938) (13938) | [Bonecreeper Stylus] | À distance (baguette) | +5 Int, +11 PS | 12.6 % | déjà dans la liste cible |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Burial Shawl](https://www.wowhead.com/forever/item=18681) (18681) — Épaules (tissu) — +16 Int, +4 End, +20 PS
- [Necropile Robe](https://www.wowhead.com/forever/item=14626) (14626) — Torse (tissu) — +12 Int, +22 End, +12 Esp, +15 PS, set « Necropile Raiment »
- [Necropile Boots](https://www.wowhead.com/forever/item=14631) (14631) — Pieds (tissu) — +10 Int, +15 End, +9 Esp, +13 PS, set « Necropile Raiment »
- [Dreadmist Wraps](https://www.wowhead.com/forever/item=16705) (16705) — Mains (tissu) — +9 Int, +13 End, +14 Esp, +1.0% toucher, set « Dreadmist Raiment », LqE
- [Necropile Leggings](https://www.wowhead.com/forever/item=14632) (14632) — Jambes (tissu) — +18 Int, +21 End, +12 Esp, +8 PS, set « Necropile Raiment »
- [Necropile Mantle](https://www.wowhead.com/forever/item=14633) (14633) — Épaules (tissu) — +11 Int, +17 End, +9 Esp, +9 PS, set « Necropile Raiment »
- [Magister's Gloves](https://www.wowhead.com/forever/item=16684) (16684) — Mains (tissu) — +14 Int, +8 End, +14 Esp, +7 PS, set « Magister's Regalia », LqE

**Récompenses de quête liées au donjon** :

- [Dancing Sliver](https://www.wowhead.com/forever/item=15854) (15854) — quête « Dawn's Gambit » — Deux mains (bâton) — +12 Int, +29 Esp, +68 PS

### Images des boss

- Régisseuse sanglante de Kirtonos : <https://warcraft.wiki.gg/images/Blood_Steward_of_Kirtonos.jpg?32105a>
- Kirtonos le Héraut : <https://warcraft.wiki.gg/images/Kirtonos_the_Herald.jpg?effedc>
- Jandice Barov : <https://warcraft.wiki.gg/images/Jandice_Barov_HS.jpg?e1c0dd>
- Cliquettripes : <https://warcraft.wiki.gg/images/Rattlegore_Hearthstone.jpg?135a17>
- Marduk Noirétang : <https://warcraft.wiki.gg/images/Marduk_Blackpool.jpg?73f52e>
- Vectus : <https://warcraft.wiki.gg/images/Vectus.jpg?eb990e>
- Chevalier de la mort Ravassombre : <https://warcraft.wiki.gg/images/Darkreaver.jpg?a12ae0>
- Ras Murmegivre : <https://warcraft.wiki.gg/images/Bonelord_Frostwhisper_HS.jpg?716bb3>
- Kormok : <https://warcraft.wiki.gg/images/Kormok.jpg?bad1e3>
- Instructeur Malicia : <https://warcraft.wiki.gg/images/Soulciologist_Malicia_HS.jpg?dcb33a>
- Docteur Theolen Krastinov : <https://warcraft.wiki.gg/images/Doctor_Theolen_Krastinov_New.jpg?d414ee>
- Gardien du savoir Polkelt : <https://warcraft.wiki.gg/images/Lorekeeper_Polkelt.jpg?88659f>
- Le Voracien : <https://warcraft.wiki.gg/images/Ravenian_Andorhal.jpg?74f6d3>
- Seigneur Alexei Barov : <https://warcraft.wiki.gg/images/Stouthoof_Barov_HS.jpg?6df03b>
- Dame Illucia Barov : <https://warcraft.wiki.gg/images/Mindrender_Illucia.jpg?6474d7>
- Sombre Maître Gandling : <https://warcraft.wiki.gg/images/Disciplinarian_Gandling_HS.jpg?e2ed4e>

## 4. Stratholme – côté vivant (Porte principale) (Stratholme – Main Gate (Live)) — niveau 58-60

Clé JSON : `strat_live`

**Schéma (ordre de passage)** : Porte principale → Place du Roi : **EZRA GRIMM**, (Krân), Coursier → rue du Marché : (Forresten), Le Condamné, [3 boîtes aux lettres → **POSTIER MALOWN**] → Timmy → cour : **WILLEY** → Bastion : Malor, (Forgeur), **GALFORD** → **DATHROHAN/BALNAZZAR** (fin) (+ Jarien et Sothos invoqués)

**Plan détaillé** : Porte principale (portail nord de Stratholme, Maleterres de l'Est). Place du Roi : Ezra Grimm (ancien Fras Siabi) dans sa boutique de tabac, première à gauche ; Krân (rare) ; le Coursier de Stratholme (clés des boîtes aux lettres). Rue du Marché : Hearthsinger Forresten (rare), Le Condamné. En ouvrant 3 boîtes aux lettres avec les clés du Coursier, Postier Malown apparaît. Devant la cour du Bastion écarlate : Timmy le Cruel. Maître canonnier Willey : dans la cour avec les fusiliers cramoisis (classic, position exacte à confirmer). Bastion écarlate : Malor le Zélé (Salle des lumières), Forgeur de marteaux cramoisi (invoqué en pillant le plan de forge), Archiviste Galford (archives, brûler les archives), puis la salle du Grand croisé Dathrohan -> Balnazzar (dernier boss côté vivant) ; Jarien et Sothos s'invoquent dans cette salle (T0.5). Route mage : Ezra -> Willey -> Galford -> Balnazzar (+ Malown si clés).

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-Stratholme.jpg?9c15ce> ; <https://warcraft.wiki.gg/images/Stratholme_bosses.jpg?923abd>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [10393](https://www.wowhead.com/forever/npc=10393) | Krân | Skul | Place du Roi | 0 | oui | Rare, près de l'entrée. |
| 2 | [11058](https://www.wowhead.com/forever/npc=11058) | Ezra Grimm | Ezra Grimm | Place du Roi (boutique) | 1 | non | Boutique de tabac, première rue à gauche. Remplace Fras Siabi ; butin Forever neuf. |
| 3 | [10558](https://www.wowhead.com/forever/npc=10558) | Hearthsinger Forresten | Hearthsinger Forresten | Rue du Marché | 0 | oui | Rare. |
| 4 | [10516](https://www.wowhead.com/forever/npc=10516) | Le Condamné | The Unforgiven | Rue du Marché | 1 | non | Rue du Marché. |
| 5 | [11143](https://www.wowhead.com/forever/npc=11143) | Postier Malown | Postmaster Malown | Place du Roi / rue du Marché | 1 | oui | Invoqué en ouvrant la 3e boîte aux lettres (clés du Coursier de Stratholme). |
| 6 | [10808](https://www.wowhead.com/forever/npc=10808) | Timmy le Cruel | Timmy the Cruel | Devant la cour du Bastion | 1 ? | non | Apparaît devant la cour du Bastion écarlate quand on l'a nettoyée. Classé « Élite rare » : Réal incertain. |
| 7 | [11032](https://www.wowhead.com/forever/npc=11032) | Malor le Zélé | Malor the Zealous | Bastion écarlate (Salle des lumières) | 1 | non | Dans le Bastion. Butin Forever neuf (pas pour mage). |
| 8 | [11120](https://www.wowhead.com/forever/npc=11120) | Forgeur de marteaux cramoisi | Crimson Hammersmith | Bastion écarlate | 0 ? | oui | Invoqué en pillant le plan de forge ; butin Forever neuf (masses). |
| 9 | [10997](https://www.wowhead.com/forever/npc=10997) | Maître canonnier Willey | Cannon Master Willey | Cour du Bastion | 1 | non | Avec ses fusiliers ; position classic à confirmer. |
| 10 | [10811](https://www.wowhead.com/forever/npc=10811) | Archiviste Galford | Archivist Galford | Bastion écarlate (archives) | 1 | non | Salle des archives du Bastion. |
| 11 | [10812](https://www.wowhead.com/forever/npc=10812) | Grand croisé Dathrohan | Grand Crusader Dathrohan | Bastion écarlate (salle du Grand croisé) | 3 | non | Se transforme en Balnazzar. Dernier boss côté vivant (3 Réaux). |
| 12 | [16101](https://www.wowhead.com/forever/npc=16101) | Jarien | Jarien | Salle du Grand croisé | 0 ? | oui | Invoqué avec Sothos (Brasero d'appel, T0.5). Coffre « Sothos and Jarien's Heirlooms ». |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Ezra Grimm | [Luxurious Smoking Jacket](https://www.wowhead.com/forever/item=276394) (276394) | [Luxurious Smoking Jacket] | Torse (tissu) | +18 Int, +17 PS | 28.3 % |  |
| Ezra Grimm | [Grimm's Packing Gloves](https://www.wowhead.com/forever/item=276395) (276395) | [Grimm's Packing Gloves] | Mains (tissu) | +20 End, +1.0% toucher | 27.6 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Hearthsinger Forresten | [Magister's Boots](https://www.wowhead.com/forever/item=16682) (16682) | Bottes de magistère | Pieds (tissu) | +14 Int, +7 End, +14 Esp, +9 PS, set « Magister's Regalia » | 17.8 % |  |
| Postier Malown | [The Postmaster's Tunic](https://www.wowhead.com/forever/item=13388) (13388) | [The Postmaster's Tunic] | Torse (tissu) | +20 Int, +13 End, +10 Esp, +18 PS, set « The Postmaster » | 19.9 % |  |
| Postier Malown | [The Postmaster's Band](https://www.wowhead.com/forever/item=13390) (13390) | [The Postmaster's Band] | Tête (tissu) | +25 Int, +10 End, +10 Esp, +15 PS, set « The Postmaster » | 5.2 % |  |
| Postier Malown | [The Postmaster's Trousers](https://www.wowhead.com/forever/item=13389) (13389) | [The Postmaster's Trousers] | Jambes (tissu) | +20 Int, +12 End, +15 Esp, +13 PS, set « The Postmaster » | 15.9 % |  |
| Postier Malown | [The Postmaster's Treads](https://www.wowhead.com/forever/item=13391) (13391) | [The Postmaster's Treads] | Pieds (tissu) | +15 Int, +14 End, +6 Esp, +9 PS, set « The Postmaster » | 14.6 % |  |
| Postier Malown | [The Postmaster's Seal](https://www.wowhead.com/forever/item=13392) (13392) | [The Postmaster's Seal] | Doigt | +3 Int, +6 End, +12 Esp, +13 PS, set « The Postmaster » | 18.6 % |  |
| Maître canonnier Willey | [Redemption](https://www.wowhead.com/forever/item=22406) (22406) | [Redemption] | Deux mains (bâton) | +12 Esp, soins +131 / dégâts +43, 12 mp5 | 17.3 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Maître canonnier Willey | [Nacreous Shell Necklace](https://www.wowhead.com/forever/item=22403) (22403) | [Nacreous Shell Necklace] | Cou | +8 Int, +7 End, +9 PS, +1.0% toucher | 17.6 % | déjà dans la liste cible |
| Maître canonnier Willey | [Cannonball Runner](https://www.wowhead.com/forever/item=13382) (13382) | [Cannonball Runner] | Bijou | +0.5% toucher | 19.4 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Grand croisé Dathrohan | [Gift of the Elven Magi](https://www.wowhead.com/forever/item=13360) (13360) | [Gift of the Elven Magi] | Main droite (dague) | +10 Int, +6 End, +7 Esp, soins +135 / dégâts +45 | — | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Grand croisé Dathrohan | [Shroud of the Nathrezim](https://www.wowhead.com/forever/item=18720) (18720) | [Shroud of the Nathrezim] | Épaules (tissu) | +16 Int, +8 Esp, +7 PS, +1.0% crit | — |  |
| Grand croisé Dathrohan | [Fire Striders](https://www.wowhead.com/forever/item=13369) (13369) | [Fire Striders] | Pieds (tissu) | +5 Esp, +29 Feu | — |  |
| Grand croisé Dathrohan | [Star of Mystaria](https://www.wowhead.com/forever/item=12103) (12103) | [Star of Mystaria] | Cou | +7 Int, +7 End, +7 Esp, +1.3% toucher | — | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Grand croisé Dathrohan | [Band of Mending](https://www.wowhead.com/forever/item=22334) (22334) | [Band of Mending] | Doigt | +7 Int, +7 End, +6 Esp, soins +31 / dégâts +10 | 2.0 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Jarien | [Scepter of Interminable Focus](https://www.wowhead.com/forever/item=22329) (22329) | [Scepter of Interminable Focus] | Main gauche (tenu) | +8 Int, +8 Esp, +0.5% toucher, +1.0% crit | — |  |
| Jarien | [Ironweave Robe](https://www.wowhead.com/forever/item=22301) (22301) | [Ironweave Robe] | Torse (tissu) | +15 Int, +24 End, pénétration 3, set « Ironweave Battlesuit » | — | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Sacred Cloth Leggings](https://www.wowhead.com/forever/item=18745) (18745) — Jambes (tissu) — +19 Int, +12 End, +12 Esp, +14 PS, LqE
- [Magister's Belt](https://www.wowhead.com/forever/item=16685) (16685) — Taille (tissu) — +21 Int, +6 End, +7 PS, pénétration 1, set « Magister's Regalia », LqE
- [Dreadmist Belt](https://www.wowhead.com/forever/item=16702) (16702) — Taille (tissu) — +14 Int, +10 End, +9 Esp, +9 PS, pénétration 1, set « Dreadmist Raiment », LqE

**Récompenses de quête liées au donjon** :

- [Band of the Penitent](https://www.wowhead.com/forever/item=13217) (13217) — quête « Houses of the Holy » — Doigt — +1.0% crit — seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher
- [Blood of the Martyr](https://www.wowhead.com/forever/item=17045) (17045) — quête « Aurius' Reckoning » — Doigt — +10 Int, +10 End, +12 PS

### Images des boss

- Krân : <https://warcraft.wiki.gg/images/Skul.jpg?5d322a>
- Ezra Grimm : <https://warcraft.wiki.gg/images/Ezra_Grimm.jpg?21f5b3>
- Hearthsinger Forresten : <https://warcraft.wiki.gg/images/Hearthsinger_Forresten.jpg?980ee4>
- Le Condamné : <https://warcraft.wiki.gg/images/The_Unforgiven.jpg?de91e1>
- Postier Malown : <https://warcraft.wiki.gg/images/Postmaster_Malown.jpg?184141>
- Timmy le Cruel : <https://warcraft.wiki.gg/images/Timmy.jpg?e01fb7>
- Malor le Zélé : <https://warcraft.wiki.gg/images/Malor.jpg?4a03a8>
- Forgeur de marteaux cramoisi : <https://warcraft.wiki.gg/images/Crimson_Hammersmith.jpg?91cf00>
- Maître canonnier Willey : <https://warcraft.wiki.gg/images/Cannon_Master_Willey.jpg?b8b3d6>
- Archiviste Galford : <https://warcraft.wiki.gg/images/Archivist_Galford.jpg?e49d24>
- Grand croisé Dathrohan : <https://warcraft.wiki.gg/images/Saidan_Dathrohan_comic.jpg?2ca188>
- Jarien : <https://warcraft.wiki.gg/images/Jarien.jpg?148e42>

## 5. Stratholme – côté mort-vivant (Entrée de service) (Stratholme – Service Entrance (Undead)) — niveau 58-60

Clé JSON : `strat_undead`

**Schéma (ordre de passage)** : Entrée de service → Gantelet : **BARTHILAS**, (Échine-de-pierre) → ziggourats : Nerub'enkan / **ANASTARI** / Maleki → Place de l'abattoir : **RAMSTEIN** (+ Fabricant d'épées invoqué) → vagues → **RIVENDARE** (fin)

**Plan détaillé** : Entrée de service (portail est). Selon JudgeHype, la Clé de la ville (Magistrat Barthilas) sert à l'entrée de service côté mort-vivant. Le Gantelet : Barthilas au début, Échine-de-pierre (rare). Trois ziggourats (ordre libre) : Nerub'enkan, Baronne Anastari, Maleki le Blafard ; tuer les acolytes et le boss de chaque ziggourat ouvre la Place de l'abattoir. Place de l'abattoir : Ramstein Grandgosier, puis vagues d'abominations et Gardes noirs. Abattoir : Baron Rivendare (dernier boss). Fabricant d'épées de la Garde noire : invoqué en pillant le plan de forge (optionnel). Route mage : Barthilas -> Anastari -> Nerub'enkan -> Maleki -> Ramstein -> Rivendare.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-Stratholme1.jpg?46c8c8> ; <https://warcraft.wiki.gg/images/Stratholme_bosses.jpg?923abd>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [10435](https://www.wowhead.com/forever/npc=10435) | Magistrat Barthilas | Magistrate Barthilas | Le Gantelet | 1 | non | Au début du côté mort-vivant. Donne la Clé de la ville. |
| 2 | [10809](https://www.wowhead.com/forever/npc=10809) | Echine-de-pierre | Stonespine | Le Gantelet | 0 | oui | Rare. |
| 3 | [10437](https://www.wowhead.com/forever/npc=10437) | Nerub'enkan | Nerub'enkan | Ziggourat | 1 | non | Une des trois ziggourats. |
| 4 | [10436](https://www.wowhead.com/forever/npc=10436) | Baronne Anastari | Baroness Anastari | Ziggourat | 1 | non | Une des trois ziggourats. |
| 5 | [10438](https://www.wowhead.com/forever/npc=10438) | Maleki le Blafard | Maleki the Pallid | Ziggourat | 1 | non | Une des trois ziggourats. |
| 6 | [10439](https://www.wowhead.com/forever/npc=10439) | Ramstein Grandgosier | Ramstein the Gorger | Place de l'abattoir | 1 | non | La porte s'ouvre après les trois ziggourats. |
| 7 | [11121](https://www.wowhead.com/forever/npc=11121) | Fabricant d'épées de la Garde noire | Black Guard Swordsmith | Place de l'abattoir | 0 ? | oui | Invoqué en pillant le plan de forge ; butin Forever neuf (pas pour mage). |
| 8 | [10440](https://www.wowhead.com/forever/npc=10440) | Baron Rivendare | Baron Rivendare | Abattoir | 3 | non | Dernier boss (3 Réaux), après les abominations et les Gardes noirs. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Magistrat Barthilas | [Crimson Felt Hat](https://www.wowhead.com/forever/item=18727) (18727) | [Crimson Felt Hat] | Tête (tissu) | +10 Int, +8 End, +10 Esp, +30 PS | 14.7 % | déjà dans la liste cible |
| Magistrat Barthilas | [Key to the City](https://www.wowhead.com/forever/item=12382) (12382) | Clé de la ville | ? | — | 90.8 % | objet de quête / clé |
| Nerub'enkan | [Thuzadin Sash](https://www.wowhead.com/forever/item=18740) (18740) | [Thuzadin Sash] | Taille (tissu) | +12 Int, +11 End, +11 Esp, +12 PS | 17.3 % |  |
| Baronne Anastari | [Coldtouch Phantom Wraps](https://www.wowhead.com/forever/item=13535) (13535) | [Coldtouch Phantom Wraps] | Torse (tissu) | +20 Givre, +1.0% toucher | 10.2 % | Givre uniquement |
| Baronne Anastari | [Shadowy Laced Handwraps](https://www.wowhead.com/forever/item=18730) (18730) | [Shadowy Laced Handwraps] | Mains (tissu) | +15 Int, +11 PS, 3 mp5 | 17.5 % |  |
| Maleki le Blafard | [Skull of Burning Shadows](https://www.wowhead.com/forever/item=13524) (13524) | [Skull of Burning Shadows] | Main gauche (tenu) | +1.0% toucher | 17.6 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Ramstein Grandgosier | [Soulstealer Mantle](https://www.wowhead.com/forever/item=13374) (13374) | [Soulstealer Mantle] | Épaules (tissu) | +22 Int, +1.0% toucher | 10.5 % |  |
| Baron Rivendare | [Magister's Leggings](https://www.wowhead.com/forever/item=16687) (16687) | Jambières de magistère | Jambes (tissu) | +15 Int, +12 End, +21 Esp, +7 PS, +0.9% toucher, set « Magister's Regalia » | 9.4 % | déjà dans la liste cible |
| Baron Rivendare | [Thuzadin Mantle](https://www.wowhead.com/forever/item=22412) (22412) | [Thuzadin Mantle] | Épaules (tissu) | +18 Int, +11 End, +15 PS | 18.2 % |  |
| Baron Rivendare | [Dreadmist Leggings](https://www.wowhead.com/forever/item=16699) (16699) | Jambières de Brume-funeste | Jambes (tissu) | +14 Int, +15 End, +21 Esp, +12 PS, set « Dreadmist Raiment » | 9.8 % |  |
| Baron Rivendare | [Robes of the Exalted](https://www.wowhead.com/forever/item=13346) (13346) | [Robes of the Exalted] | Torse (tissu) | +8 Int, +25 Esp, soins +40 / dégâts +13 | 13.8 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Baron Rivendare | [Seal of Rivendare](https://www.wowhead.com/forever/item=13345) (13345) | [Seal of Rivendare] | Doigt | +17 Int, +8 PS | 14.8 % |  |
| Baron Rivendare | [Devout Skirt](https://www.wowhead.com/forever/item=16694) (16694) | Pantalon de dévot | Jambes (tissu) | +15 Int, +12 End, +23 Esp, soins +24 / dégâts +8, set « Vestments of the Devout » | 9.4 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Sacred Cloth Leggings](https://www.wowhead.com/forever/item=18745) (18745) — Jambes (tissu) — +19 Int, +12 End, +12 Esp, +14 PS, LqE
- [Magister's Belt](https://www.wowhead.com/forever/item=16685) (16685) — Taille (tissu) — +21 Int, +6 End, +7 PS, pénétration 1, set « Magister's Regalia », LqE
- [Dreadmist Belt](https://www.wowhead.com/forever/item=16702) (16702) — Taille (tissu) — +14 Int, +10 End, +9 Esp, +9 PS, pénétration 1, set « Dreadmist Raiment », LqE

**Récompenses de quête liées au donjon** :

- [Band of the Penitent](https://www.wowhead.com/forever/item=13217) (13217) — quête « Houses of the Holy » — Doigt — +1.0% crit — seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher
- [Blood of the Martyr](https://www.wowhead.com/forever/item=17045) (17045) — quête « Aurius' Reckoning » — Doigt — +10 Int, +10 End, +12 PS

### Images des boss

- Magistrat Barthilas : <https://warcraft.wiki.gg/images/Barthilas_small.jpg?a5ebdc>
- Echine-de-pierre : <https://warcraft.wiki.gg/images/Stonespine.jpg?600ea1>
- Nerub'enkan : <https://warcraft.wiki.gg/images/Nerub%27enkan.jpg?cb9a5c>
- Baronne Anastari : <https://warcraft.wiki.gg/images/Baroness_Anastari.jpg?b89043>
- Maleki le Blafard : <https://warcraft.wiki.gg/images/Maleki_the_Pallid.jpg?299539>
- Ramstein Grandgosier : <https://warcraft.wiki.gg/images/Ramstein_the_Gorger.jpg?2cc866>
- Fabricant d'épées de la Garde noire : <https://warcraft.wiki.gg/images/Black_Guard_Swordsmith.jpg?7d4a3f>
- Baron Rivendare : <https://warcraft.wiki.gg/images/Baron_Rivendare_TCG.jpg?49fb98>

## 6. Hache-Tripes Est (Dire Maul East (Warpwood Quarter)) — niveau 56-60

Clé JSON : `dm_east`

**Schéma (ordre de passage)** : Entrée Est → **PUSILLIN** (poursuite, Clé en croissant) → Lethtendris (+ Pimgib) → Hydrogénos → Zevrim → Vieil Ecorcefer (porte) → **ALZZIN** (fin) (+ Isalien invoquée)

**Plan détaillé** : Hache-Tripes (Féralas). Entrée principale de l'aile Est (quartier de Crochebois) ; la porte arrière (pavillon de Lariss) s'ouvre avec la Clé en croissant. Pusillin au début : lui parler, le suivre à ses arrêts, le tuer -> Clé en croissant (ouvre les ailes Nord et Ouest). Ensuite : Lethtendris (avec Pimgib) dans une salle à l'étage, Hydrogénos dans le bassin, Zevrim Thornhoof dans la fosse rituelle, Vieil Ecorcefer (ouvre la porte vers Alzzin), Alzzin le Modeleur au Sanctuaire d'Eldretharr (dernier boss). Isalien s'invoque à l'emplacement d'Alzzin (T0.5). Route mage : Pusillin (clé + Obsidian Bauble) -> Hydrogénos -> Alzzin.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-DireMaul5.jpg?a48027> ; <https://warcraft.wiki.gg/images/WorldMap-DireMaul6.jpg?cb1da8> ; <https://warcraft.wiki.gg/images/Dire_Maul_bosses.jpg?fd269a>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [14354](https://www.wowhead.com/forever/npc=14354) | Pusillin | Pusillin | Entrée / poursuite | 1 | non | Poursuite dans l'aile ; donne la Clé en croissant (74 %). |
| 2 | [14327](https://www.wowhead.com/forever/npc=14327) | Lethtendris | Lethtendris | Salle à l'étage | 1 | non | Avec son familier Pimgib. |
| 3 | [14349](https://www.wowhead.com/forever/npc=14349) | Pimgib | Pimgib | Salle à l'étage | 0 | oui | Familier de Lethtendris (butin démoniste). |
| 4 | [13280](https://www.wowhead.com/forever/npc=13280) | Hydrogénos | Hydrospawn | Bassin | 1 | non | Élémentaire d'eau du bassin. |
| 5 | [11490](https://www.wowhead.com/forever/npc=11490) | Zevrim Thornhoof | Zevrim Thornhoof | Fosse rituelle | 1 | non | Dans la fosse des satyres. |
| 6 | [11491](https://www.wowhead.com/forever/npc=11491) | Vieil Ecorcefer | Old Ironbark | Porte d'Alzzin | 0 ? | non | Ouvre la porte vers Alzzin (pas dans le Dungeon Journal). |
| 7 | [11492](https://www.wowhead.com/forever/npc=11492) | Alzzin le Modeleur | Alzzin the Wildshaper | Sanctuaire d'Eldretharr | 3 | non | Dernier boss (3 Réaux). |
| 8 | [16097](https://www.wowhead.com/forever/npc=16097) | Isalien | Isalien | Sanctuaire d'Eldretharr | 1 ? | oui | Invoquée avec le Brasero d'appel (T0.5) après Alzzin. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Pusillin | [Obsidian Bauble](https://www.wowhead.com/forever/item=18316) (18316) | [Obsidian Bauble] | Main gauche (tenu) | +9 Int, +15 PS, +0.5% crit | 21.0 % | déjà possédé |
| Pusillin | [Crescent Key](https://www.wowhead.com/forever/item=18249) (18249) | Clé en croissant | ? | — | 74.1 % | objet de quête / clé |
| Lethtendris | [Quel'dorai Channeling Rod](https://www.wowhead.com/forever/item=18311) (18311) | [Quel'dorai Channeling Rod] | Deux mains (bâton) | +18 Int, +8 End, +8 Esp, soins +124 / dégâts +41, 8 mp5 | 24.6 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Hydrogénos | [Tempest Talisman](https://www.wowhead.com/forever/item=18317) (18317) | [Tempest Talisman] | Cou | +6 Int, +6 Esp, soins +7 / dégâts +2, +1.0% crit | 17.2 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Alzzin le Modeleur | [Ring of Demonic Guile](https://www.wowhead.com/forever/item=18314) (18314) | [Ring of Demonic Guile] | Doigt | +10 Int, +1.0% toucher, 4 mp5 | 17.9 % |  |
| Alzzin le Modeleur | [Whipvine Cord](https://www.wowhead.com/forever/item=18327) (18327) | [Whipvine Cord] | Taille (tissu) | +9 Int, soins +29 / dégâts +10, 6 mp5 | 17.0 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Isalien | [Ironweave Gloves](https://www.wowhead.com/forever/item=22304) (22304) | [Ironweave Gloves] | Mains (tissu) | +11 Int, +17 End, pénétration 3, set « Ironweave Battlesuit » | 19.0 % | Ironweave (Forever) : peu ou pas de PS sur la pièce ; le bonus 5 pièces donne +23 PS |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496) (18496) — Dos — +10 Int, +1.0% crit
- [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) (18497) — Poignets (tissu) — +10 Int, +6 End, +6 Esp, +12 PS
- [Wand of Arcane Potency](https://www.wowhead.com/forever/item=18338) (18338) — À distance (baguette) — +16 Arcanes, LqE
- [Libram of Focus](https://www.wowhead.com/forever/item=18333) (18333) — ? — — — Libram BoE : butin aléatoire des monstres de Hache-Tripes (classic) ; à rendre à l'Athenaeum (Hache-Tripes Ouest) pour l'Arcanum de focalisation (+8 PS tête/jambes). Source Forever non confirmée.

**Récompenses de quête liées au donjon** :

- [Incanter's Pantaloons](https://www.wowhead.com/forever/item=270127) (270127) — quête « Pusillin and the Elder Azj'Tordin » — Jambes (tissu) — +13 Int, +14 PS, 5 mp5
- [Lorespinner](https://www.wowhead.com/forever/item=18491) (18491) — quête « Lethtendris's Web » — Main droite (dague) — +6 Int, +5 End, +5 Esp, soins +124 / dégâts +41, 3 mp5 — objet de soigneur : seule la partie « dégâts » compte pour un mage

### Images des boss

- Pusillin : <https://warcraft.wiki.gg/images/Pusillin.jpg?c11067>
- Lethtendris : <https://warcraft.wiki.gg/images/Statue_NPC_Lethtendris_Pose.png?49afbb>
- Pimgib : <https://warcraft.wiki.gg/images/Pimgib.jpg?45b0ce>
- Hydrogénos : <https://warcraft.wiki.gg/images/Hydrospawn.jpg?df9a93>
- Zevrim Thornhoof : <https://warcraft.wiki.gg/images/Zevrim_Thornhoof.jpg?d88323>
- Vieil Ecorcefer : <https://warcraft.wiki.gg/images/Old_Ironbark.jpg?9fcc88>
- Alzzin le Modeleur : <https://warcraft.wiki.gg/images/Alzzin_the_Wildshaper.jpg?61abf4>
- Isalien : <https://warcraft.wiki.gg/images/Isalien.jpg?8d352c>

## 7. Hache-Tripes Ouest (Dire Maul West (Capital Gardens)) — niveau 56-60

Clé JSON : `dm_west`

**Schéma (ordre de passage)** : Entrée Ouest → **TENDRIS** → Cour des Bien-nés : **KALENDRIS**, Illyanna, (Tsu'zee) → 5 pylônes → **IMMOL'THAR** → **TORTHELDRIN** (Athenaeum, fin)

**Plan détaillé** : Aile Ouest (Jardins de la capitale). Clé en croissant pour les portes intérieures. Tendris Crochebois garde l'entrée des Jardins. Cinq pylônes à désactiver (tuer leurs gardiens) pour faire tomber le champ de force d'Immol'thar. Cour des Bien-nés : Illyanna Ravenoak, Magistère Kalendris, Tsu'zee (rare). Prison d'Immol'thar au centre, puis Prince Tortheldrin dans l'Athenaeum (dernier boss). La bibliothèque (Athenaeum) est où l'on rend les librams (Libram de focalisation -> Arcanum de focalisation). Seigneur Hel'nurath : quête démoniste (Destrier de l'effroi). Route mage : Tendris -> Kalendris -> pylônes -> Immol'thar -> Tortheldrin.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-DireMaul2.jpg?2cda6f> ; <https://warcraft.wiki.gg/images/WorldMap-DireMaul3.jpg?2b5287> ; <https://warcraft.wiki.gg/images/WorldMap-DireMaul4.jpg?d4c8f7>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [11489](https://www.wowhead.com/forever/npc=11489) | Tendris Crochebois | Tendris Warpwood | Jardins de la capitale | 1 | non | À l'entrée de l'aile. |
| 2 | [11487](https://www.wowhead.com/forever/npc=11487) | Magistère Kalendris | Magister Kalendris | Cour des Bien-nés | 1 | non | Dans la Cour. |
| 3 | [11488](https://www.wowhead.com/forever/npc=11488) | Illyanna Ravenoak | Illyanna Ravenoak | Cour des Bien-nés | 1 | non | Avec son familier Ferra. |
| 4 | [11467](https://www.wowhead.com/forever/npc=11467) | Tsu'zee | Tsu'zee | Cour des Bien-nés | 0 | oui | Rare, furtive. |
| 5 | [11496](https://www.wowhead.com/forever/npc=11496) | Immol'thar | Immol'thar | Prison centrale | 1 | non | Après la désactivation des 5 pylônes. |
| 6 | [11486](https://www.wowhead.com/forever/npc=11486) | Prince Tortheldrin | Prince Tortheldrin | Athenaeum | 3 | non | Dernier boss (3 Réaux). |
| 7 | [14506](https://www.wowhead.com/forever/npc=14506) | Seigneur Hel'nurath | Lord Hel'nurath | Aile Ouest | 0 ? | oui | Quête démoniste ; invocation. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Tendris Crochebois | [Stoneflower Staff](https://www.wowhead.com/forever/item=18353) (18353) | [Stoneflower Staff] | Deux mains (bâton) | +24 Int, +70 PS, +1.0% crit | 23.0 % |  |
| Magistère Kalendris | [Amplifying Cloak](https://www.wowhead.com/forever/item=18350) (18350) | [Amplifying Cloak] | Dos | +14 Esp, +15 PS | 18.5 % |  |
| Illyanna Ravenoak | [Padre's Trousers](https://www.wowhead.com/forever/item=18386) (18386) | [Padre's Trousers] | Jambes (tissu) | +20 Int, soins +37 / dégâts +12, 7 mp5 | 19.8 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Tsu'zee | [Threadbare Trousers](https://www.wowhead.com/forever/item=18346) (18346) | [Threadbare Trousers] | Jambes (tissu) | +18 End, +23 PS | 38.4 % |  |
| Tsu'zee | [Brightspark Gloves](https://www.wowhead.com/forever/item=18387) (18387) | [Brightspark Gloves] | Mains (tissu) | +16 Int, +9 End, +1.0% crit | 22.7 % |  |
| Immol'thar | [Robe of Everlasting Night](https://www.wowhead.com/forever/item=18385) (18385) | [Robe of Everlasting Night] | Torse (tissu) | +13 Int, +11 End, +5 Esp, +27 PS | 17.6 % |  |
| Immol'thar | [Cloak of the Cosmos](https://www.wowhead.com/forever/item=18389) (18389) | [Cloak of the Cosmos] | Dos | +14 Int, +7 End, soins +20 / dégâts +7 | 19.4 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Prince Tortheldrin | [Mind Carver](https://www.wowhead.com/forever/item=18396) (18396) | [Mind Carver] | Main droite (épée) | +72 PS | 19.8 % |  |
| Seigneur Hel'nurath | [Diabolic Mantle](https://www.wowhead.com/forever/item=18757) (18757) | [Diabolic Mantle] | Épaules (tissu) | +16 End, +17 Feu, 5 mp5 | 26.0 % |  |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496) (18496) — Dos — +10 Int, +1.0% crit
- [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) (18497) — Poignets (tissu) — +10 Int, +6 End, +6 Esp, +12 PS
- [Wand of Arcane Potency](https://www.wowhead.com/forever/item=18338) (18338) — À distance (baguette) — +16 Arcanes, LqE
- [Libram of Focus](https://www.wowhead.com/forever/item=18333) (18333) — ? — — — Libram BoE : butin aléatoire des monstres de Hache-Tripes (classic) ; à rendre à l'Athenaeum (Hache-Tripes Ouest) pour l'Arcanum de focalisation (+8 PS tête/jambes). Source Forever non confirmée.

### Images des boss

- Tendris Crochebois : <https://warcraft.wiki.gg/images/Tendris_Warpwood.jpg?d25787>
- Magistère Kalendris : <https://warcraft.wiki.gg/images/Magister_Kalendris.jpg?29a922>
- Illyanna Ravenoak : <https://warcraft.wiki.gg/images/Illyanna_Ravenoak.jpg?658750>
- Tsu'zee : <https://warcraft.wiki.gg/images/Tsu%27zee.jpg?79f2ae>
- Immol'thar : <https://warcraft.wiki.gg/images/Immol%27thar.png?776d7e>
- Prince Tortheldrin : <https://warcraft.wiki.gg/images/Tortheldrin.jpg?54a93f>
- Seigneur Hel'nurath : <https://warcraft.wiki.gg/images/Lord_Hel%27nurath_Broken_Shore.jpg?9bec32>

## 8. Hache-Tripes Nord (Dire Maul North (Gordok Commons)) — niveau 56-60

Clé JSON : `dm_north`

**Schéma (ordre de passage)** : Porte (Clé en croissant) → Mol'dar → Kreeg → Fengus → Slip'kik → Kromcrush → **CHO'RUSH + ROI GORDOK** (fin) → Mizzle : **coffre de tribut** (si gardes épargnés)

**Plan détaillé** : Aile Nord (Communs des Gordok), porte ouverte par la Clé en croissant. Ordre : Garde Mol'dar -> Kreeg le Marteleur (ivrogne ; vendeur si on le laisse en vie) -> Garde Fengus -> Garde Slip'kik -> Capitaine Kromcrush -> Roi Gordok + Cho'Rush l'Observateur. « Tribut » : ne tuer QUE le roi et Cho'Rush (ne pas tuer les gardes ni Kreeg, utiliser les pièges/« Gordok Ogre Suit ») -> Mizzle l'Ingénieux ouvre le coffre de tribut (meilleur butin : Rod of the Ogre Magi, Oddly Magical Belt, Heliotrope Cloak, Sublime Wristguards…). Chaque garde tué réduit le tribut. Route mage : faire le tribut.

**Cartes / images de lieu** : <https://warcraft.wiki.gg/images/WorldMap-DireMaul1.jpg?77cf26>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [14326](https://www.wowhead.com/forever/npc=14326) | Garde Mol'dar | Guard Mol'dar | Communs des Gordok | 1 | oui | Premier garde ; à éviter pour le tribut. |
| 2 | [14322](https://www.wowhead.com/forever/npc=14322) | Kreeg le Marteleur | Stomper Kreeg | Communs des Gordok | 1 | oui | Ivrogne ; à épargner pour le tribut. |
| 3 | [14321](https://www.wowhead.com/forever/npc=14321) | Garde Fengus | Guard Fengus | Communs des Gordok | 1 | oui | À éviter pour le tribut. |
| 4 | [14323](https://www.wowhead.com/forever/npc=14323) | Garde Slip'kik | Guard Slip'kik | Communs des Gordok | 1 | oui | Se contourne avec le piège de glace (tribut). |
| 5 | [14325](https://www.wowhead.com/forever/npc=14325) | Capitaine Kromcrush | Captain Kromcrush | Communs des Gordok | 1 | oui | Se contourne avec le costume d'ogre (tribut). |
| 6 | [14324](https://www.wowhead.com/forever/npc=14324) | Cho'Rush l'Observateur | Cho'Rush the Observer | Salle du trône | 1 | non | Avec le Roi Gordok. |
| 7 | [11501](https://www.wowhead.com/forever/npc=11501) | Roi Gordok | King Gordok | Salle du trône | 3 | non | Dernier boss (3 Réaux). |
| 8 | [14353](https://www.wowhead.com/forever/npc=14353) | Mizzle l'Ingénieux | Mizzle the Crafty | Salle du trône | 0 ? | non | PNJ, apparaît après Gordok et donne le coffre de tribut (butin listé ici). |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Garde Mol'dar | [Gordok Inner Door Key](https://www.wowhead.com/forever/item=18268) (18268) | Clé de la porte intérieure des Gordok | ? | — | 11.7 % | objet de quête / clé |
| Garde Fengus | [Robe of Combustion](https://www.wowhead.com/forever/item=18450) (18450) | [Robe of Combustion] | Torse (tissu) | +17 Int, +26 Feu | — |  |
| Capitaine Kromcrush | [Boots of the Full Moon](https://www.wowhead.com/forever/item=18507) (18507) | [Boots of the Full Moon] | Pieds (tissu) | +12 Int, +12 End, +11 Esp, soins +26 / dégâts +9 | 22.2 % | objet de soigneur : seule la partie « dégâts » compte pour un mage |
| Roi Gordok | [Crown of the Ogre King](https://www.wowhead.com/forever/item=18526) (18526) | [Crown of the Ogre King] | Tête (tissu) | +16 Int, +12 End, +11 Esp, +1.0% crit, pénétration 4 | 22.1 % |  |
| Mizzle l'Ingénieux | [Rod of the Ogre Magi](https://www.wowhead.com/forever/item=18534) (18534) | [Rod of the Ogre Magi] | Deux mains (bâton) | +20 Int, +14 End, +11 Esp, +72 PS, +1.0% crit | — |  |
| Mizzle l'Ingénieux | [Oddly Magical Belt](https://www.wowhead.com/forever/item=18475) (18475) | [Oddly Magical Belt] | Taille (tissu) | +13 End, +16 PS | — |  |
| Mizzle l'Ingénieux | [Mindsurge Robe](https://www.wowhead.com/forever/item=18532) (18532) | [Mindsurge Robe] | Torse (tissu) | +13 Int, +12 End, soins +20 / dégâts +7, 10 mp5 | — | objet de soigneur : seule la partie « dégâts » compte pour un mage |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Heliotrope Cloak](https://www.wowhead.com/forever/item=18496) (18496) — Dos — +10 Int, +1.0% crit
- [Sublime Wristguards](https://www.wowhead.com/forever/item=18497) (18497) — Poignets (tissu) — +10 Int, +6 End, +6 Esp, +12 PS
- [Wand of Arcane Potency](https://www.wowhead.com/forever/item=18338) (18338) — À distance (baguette) — +16 Arcanes, LqE
- [Libram of Focus](https://www.wowhead.com/forever/item=18333) (18333) — ? — — — Libram BoE : butin aléatoire des monstres de Hache-Tripes (classic) ; à rendre à l'Athenaeum (Hache-Tripes Ouest) pour l'Arcanum de focalisation (+8 PS tête/jambes). Source Forever non confirmée.

### Images des boss

- Garde Mol'dar : <https://warcraft.wiki.gg/images/Guard_Mol%27dar.jpg?d3010e>
- Kreeg le Marteleur : <https://warcraft.wiki.gg/images/Stomper_Kreeg.jpg?c683b2>
- Garde Fengus : <https://warcraft.wiki.gg/images/Guard_Fengus.jpg?38dcf1>
- Garde Slip'kik : <https://warcraft.wiki.gg/images/Guard_Slip%27kik.jpg?79984d>
- Capitaine Kromcrush : <https://warcraft.wiki.gg/images/Captain_Kromcrush.jpg?fd53ab>
- Cho'Rush l'Observateur : <https://warcraft.wiki.gg/images/Cho%27Rush_the_Observer.jpg?49410c>
- Roi Gordok : <https://warcraft.wiki.gg/images/King_Gordok.jpg?32138a>
- Mizzle l'Ingénieux : <https://warcraft.wiki.gg/images/Mizzle_the_Crafty.jpg?751303>

## 9. Repaire des Noiregueules (Blackmaw Hold) — niveau 55-60 (boss de fin niveau 57)

Clé JSON : `blackmaw`

**Schéma (ordre de passage)** : Tunnel (Azshara) → Bosquet : **DIABLAAN** (Pic souillé, + rare **BROIE-DU-NOIR**) → Grotte purulente : Flétrigueule (+ rare Matriarche) → Fourré : Muflos (4 ritualistes ; rare Vagabond) → pont → Repaire : [raccourci : saut avec Chute lente] → **ESPRIT DÉLIÉ** → Ancien chaman → (rare Gortek) → **BÉHÉMOTH + GRIFFEBERT** → trou → Varrox (fin, entrée Barrow Deeps)

**Plan détaillé** : Entrée : tunnel furbolg d'Azshara (38.7, 33.4) ; le portail est sur la carte d'Hiverberceau (66.6, 84.4). Deux parties. 1) Bosquet noiregueule (extérieur, montures autorisées) : à l'est, chemin en spirale vers le Pic souillé -> Diablaan l'Enfermeur (puis rare Broie-du-noir possible). Retour, à l'est : grotte Grotte purulente -> Flétrigueule (rare Matriarche tissetunnel possible, furtive). Au sud-est : Fourré de Muflos -> Muflos l'Indompté (tuer d'abord les 4 Ritualistes legashi, -25 % de résistance chacun) ; rare Vagabond frôlelune au coin sud-est. Pont suspendu à l'est -> 2) Repaire (couloirs étroits, plusieurs niveaux). On peut sauter tout de suite du rebord (Chute lente !) pour atterrir près du Béhémoth et sauter presque tout le Repaire. Sinon : à gauche, pont en tronc, passage vers le sud -> clairière de l'Esprit délié (parler à l'Ancienne Claqueronces) -> vers l'est et le bas, mur à droite -> salle de l'Ancien chaman crin-de-sang -> sortie nord, Flagellant mangeur de chair (quête Feeding Time!) -> rampe (rare Gortek l'apprenti possible) -> à droite : Béhémoth noiregueule et Griffebert -> trou scintillant au sud -> bassin -> Varrox Mornesabot (dernier boss ; entrée du raid Barrow Deeps derrière lui). Un courant d'air ramène au Béhémoth. Route mage : Diablaan (Robes) -> [Broie-du-noir si présent] -> Flétrigueule -> pont -> Chute lente du rebord -> Béhémoth (Trousers) -> Varrox ; Esprit délié (Cowl) en remontant.

**Cartes / images de lieu** : <https://www.warcrafttavern.com/wp-content/uploads/2026/10/wow-forever-blackmaw-hold-tunnel-entrance-1024x576.webp>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [247206](https://www.wowhead.com/forever/npc=247206) | Diablaan l'Enfermeur | Impaan the Imprisoner | Bosquet – Pic souillé | 1 | non | Chemin en spirale à l'est juste après l'entrée. Invoque des diablotins. |
| 2 | [247412](https://www.wowhead.com/forever/npc=247412) | Broie-du-noir | Mopes | Bosquet – Pic souillé | 0 | oui | Rare (diablotin) qui peut apparaître après Diablaan. Staff of Sorrow 60 %. |
| 3 | [247195](https://www.wowhead.com/forever/npc=247195) | Flétrigueule | Withermaw | Bosquet – Grotte purulente | 1 | non | Gros ours qui patrouille dans la grotte au nord du Bosquet. |
| 4 | non trouvé | Matriarche tissetunnel | Tunnelweb Matriarch | Bosquet – Grotte purulente | 0 | oui | Rare furtive dans la grotte. ID PNJ non trouvé. |
| 5 | [247198](https://www.wowhead.com/forever/npc=247198) | Muflos l'Indompté | Bonesnout the Unbroken | Bosquet – Fourré de Muflos | 1 | non | Tuer d'abord les 4 Ritualistes legashi (bouclier 100 %). |
| 6 | non trouvé | Vagabond frôlelune | Moontouched Wanderer | Bosquet – Fourré de Muflos (coin SE) | 0 | oui | Rare (chouettard). ID PNJ non trouvé. |
| 7 | non trouvé | Sabella Sans-Regard | Sabella No-Eyes | Inconnue | 0 | oui | Rare citée seulement par l'infobulle de son butin (Truesight Rifle). ID et position non trouvés. |
| 8 | [247231](https://www.wowhead.com/forever/npc=247231) | Esprit délié | Unbound Spirit | Repaire – clairière au sud | 1 | non | Parler à l'Ancienne Claqueronces, détruire 3 Totems profanes. |
| 9 | [247209](https://www.wowhead.com/forever/npc=247209) | Ancien chaman crin-de-sang | Elder Shaman Bloodmane | Repaire – grande salle du bas | 1 | non | Tuer les Dévots autour avant de l'engager. |
| 10 | non trouvé | Gortek l'apprenti | Gortek the Apprentice | Repaire – rampe avant le Béhémoth | 0 | oui | Rare (chaman wolvar). ID PNJ non trouvé. |
| 11 | [247207](https://www.wowhead.com/forever/npc=247207) | Béhémoth noiregueule | Blackmaw Behemoth | Repaire – avant le trou vers Varrox | 1 | non | Combat double avec Griffebert (247996) : tuer Griffebert d'abord. |
| 12 | [247234](https://www.wowhead.com/forever/npc=247234) | Varrox Mornesabot | Varrox Bleakhoof | Repaire – bassin du fond | 3 | non | Dernier boss (3 Réaux) ; derrière lui, entrée de Barrow Deeps. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Diablaan l'Enfermeur | [Robes of Dark Summons](https://www.wowhead.com/forever/item=280057) (280057) | [Robes of Dark Summons] | Torse (tissu) | +14 End, +21 PS, +1.8% toucher | 32.0 % | déjà dans la liste cible |
| Broie-du-noir | [Staff of Sorrow](https://www.wowhead.com/forever/item=280082) (280082) | [Staff of Sorrow] | Deux mains (bâton) | +15 Int, +21 Esp, +66 PS, +1.5% toucher | 60.3 % | déjà dans la liste cible |
| Broie-du-noir | [Sad-Sack Sandals](https://www.wowhead.com/forever/item=280081) (280081) | [Sad-Sack Sandals] | Pieds (tissu) | +13 End, +0.5% crit | 38.1 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Esprit délié | [Cowl of Dark Ambition](https://www.wowhead.com/forever/item=280072) (280072) | [Cowl of Dark Ambition] | Tête (tissu) | +16 Int, +18 End, +21 PS | 31.0 % | déjà dans la liste cible |
| Béhémoth noiregueule | [Trousers of the Ebon Giant](https://www.wowhead.com/forever/item=280066) (280066) | [Trousers of the Ebon Giant] | Jambes (tissu) | +20 End, +16 Esp, +21 PS | 32.1 % |  |

**Trash / objets liés quand équipés (source : table wowtbc.gg, pas de boss dans l'infobulle)** :

- [Grove Subjugator's Blade](https://www.wowhead.com/forever/item=287034) (287034) — Une main (dague) — +6 End, +68 PS, +1.0% crit, LqE
- [Demon Worshipper's Necklace](https://www.wowhead.com/forever/item=287035) (287035) — Cou — +13 Int, +11 PS, LqE
- [Satyr's Touch](https://www.wowhead.com/forever/item=287036) (287036) — À distance (baguette) — +9 End, +0.5% toucher, LqE — seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher

**Récompenses de quête liées au donjon** :

- [Staff of Wild Beasts](https://www.wowhead.com/forever/item=260214) (260214) — quête « Claws That Rend, Tusks That Gore » — Deux mains (bâton) — +19 Esp, +52 PS, +1.0% crit

### Images des boss

- Aucune image de boss trouvée (PNJ nouveaux : pas de page wiki illustrée, captures Wowhead inaccessibles).

## 10. Terrasse du Façonneur (Shaper's Terrace) — niveau 58-60

Clé JSON : `shapers_terrace`

**Schéma (ordre de passage)** : Saut dans l'étang → Ouest : Panneau rouge → Braise → route : **TITANOSAURE** → Nord (cascade) : Panneau bleu → Serre-neigeuse → Nord-est : Tor'Rel + Izha'Rel → Panneau vert → Vitrix (facultatif à tuer) → Est : Matriarche navrecorne → Sud : Sabot-Tonnerre → goudron : Crête-venin → Panneau jaune → Fulguro → Pilier d'assimilation : **NANAYA** (fin)

**Plan détaillé** : Entrée : colline au-dessus du Refuge des Marshal, cratère d'Un'Goro (48.1, 6.1 selon Warcraft Tavern ; 56, 12 selon le wiki). Donjon ouvert en forme de cratère, montures autorisées, ordre libre. Il faut 15 cristaux de puissance de chaque couleur (rouge, bleu, vert, jaune) pour activer les 4 Panneaux d'archives, qui invoquent Braise, Serre-neigeuse, Vitrix et Fulguro ; ensuite le Panneau titan du Pilier d'assimilation (centre) invoque Nanaya (fin). Tour conseillé (sens horaire) : saut dans l'étang -> à gauche vers l'ouest -> montagne des élémentaires de feu : Panneau rouge -> Braise. Route pavée : Titanosaure. Au nord, cascades : grotte derrière la cascade gauche -> Panneau bleu -> Serre-neigeuse. Route vers l'est, chemin de terre : Tor'Rel et Izha'Rel ; porte dans la montagne -> Panneau vert -> Vitrix (très dur au début, on peut activer le panneau sans le tuer). Plus à l'est : passage vers le Pilier d'assimilation (ne pas l'activer tout de suite). Bord est : Matriarche navrecorne. Sud : Sabot-Tonnerre. Fosses de goudron (Cristal achromatique) -> au sud : Crête-venin, et juste derrière le Panneau jaune -> Fulguro. Retour au Pilier : 2 Gardiens de pierre, Panneau titan -> Nanaya. Pour un mage : Nanaya (bâton, jambes) et Titanosaure (ceinture) sont les cibles.

**Cartes / images de lieu** : <https://www.warcrafttavern.com/wp-content/uploads/2026/10/wow-forever-shapers-terrace-overhead-1024x576.webp> ; <https://www.warcrafttavern.com/wp-content/uploads/2026/10/wow-forever-shapers-terrace-entrance-1024x576.webp> ; <https://warcraft.wiki.gg/images/WorldMap-UnGoroCrater_c60.jpg?7aa095>

### Boss

| # | PNJ | Nom FR | Nom EN | Zone / aile | Réaux | Optionnel | Accès |
|---|---|---|---|---|---|---|---|
| 1 | [261974](https://www.wowhead.com/forever/npc=261974) | Braise | Cinder | Ouest – montagne (Panneau rouge) | 1 | non | Invoqué avec 15 Cristaux de puissance rouges au Panneau d'archives rouge. |
| 2 | non trouvé | Titanosaure | Titanosaur | Route pavée centrale | 1 | oui | Diablosaure patrouilleur ; nettoyer les packs autour (Peur). ID PNJ non trouvé. |
| 3 | [262297](https://www.wowhead.com/forever/npc=262297) | Serre-neigeuse | Snowtalon | Nord – grotte derrière la cascade (Panneau bleu) | 1 | non | Invoqué avec 15 cristaux bleus. Nova de givre + Cône de froid. |
| 4 | [261811](https://www.wowhead.com/forever/npc=261811) | Tor'Rel | Tor'Rel | Nord-est – chemin de terre | 1 | oui | Paire avec Izha'Rel (ID non trouvé). Tuer Tor'Rel d'abord. |
| 5 | [272561](https://www.wowhead.com/forever/npc=272561) | Vitrix | Vitrix | Nord – grotte derrière la porte (Panneau vert) | 1 | non | Invoqué avec 15 cristaux verts. Très dangereux au lancement : activer le panneau suffit pour progresser. Butin = celui de Braise, Serre-neigeuse et Fulguro. |
| 6 | [262127](https://www.wowhead.com/forever/npc=262127) | Matriarche navrecorne | Direhorn Matriarch | Bord est | 1 | oui | Ne pas se placer derrière (coup de queue). |
| 7 | [261812](https://www.wowhead.com/forever/npc=261812) | Sabot-Tonnerre | Thunderhoof | Bord sud | 1 | oui | Lézard-tonnerre ; interrompre les sorts de foudre. |
| 8 | [261813](https://www.wowhead.com/forever/npc=261813) | Crête-venin | Venomridge | Sud – fosses de goudron | 1 | oui | Poison de groupe (totem de purification utile). |
| 9 | [262081](https://www.wowhead.com/forever/npc=262081) | Fulguro | Bolt | Sud – derrière Crête-venin (Panneau jaune) | 1 | non | Invoqué avec 15 cristaux jaunes. Chaîne d'éclairs : s'écarter. |
| 10 | [261809](https://www.wowhead.com/forever/npc=261809) | Nanaya | Nanaya | Centre – Pilier d'assimilation | 3 | non | Dernier boss (3 Réaux) : Panneau titan après les 4 panneaux d'archives. |
| 11 | [261784](https://www.wowhead.com/forever/npc=261784) | Stégodon à pointes | Spiked Stegodon | Trash élite | 0 | oui | Trash ; Time-Forgotten Bindings (maille). |
| 12 | [261993](https://www.wowhead.com/forever/npc=261993) | Roi Op | King Op | Inconnue | 0 | oui | Élite rare (gorille) en base Forever, zone de la Terrasse ; aucune source sur sa position ni son butin. |

### Butin utile au mage (infobulles Wowhead Forever)

| Boss | Objet (ID) | Nom client FR | Emplacement | Stats Forever | Chance | Remarque |
|---|---|---|---|---|---|---|
| Titanosaure | [Deeproar Cord](https://www.wowhead.com/forever/item=280011) (280011) | [Deeproar Cord] | Taille (tissu) | +12 Int, +14 Esp, +1.0% crit | 51.0 % |  |
| Matriarche navrecorne | [Regal Direhorn Drape](https://www.wowhead.com/forever/item=280045) (280045) | [Regal Direhorn Drape] | Dos | +11 End, +12 PS | 32.3 % |  |
| Crête-venin | [Venomvessel Ring](https://www.wowhead.com/forever/item=280015) (280015) | [Venomvessel Ring] | Doigt | +11 End, +9 Esp, +1.1% toucher | 33.9 % | seulement toucher/crit « génériques » (Forever a unifié ces stats, cf. Neltharion's Tear) : utile pour le plafond de toucher |
| Nanaya | [Nanaya's Control Spire](https://www.wowhead.com/forever/item=280023) (280023) | [Nanaya's Control Spire] | Deux mains (bâton) | +19 Int, +72 PS, 7 mp5, pénétration 6 | 31.0 % |  |
| Nanaya | [Leggings of Curation](https://www.wowhead.com/forever/item=280025) (280025) | [Leggings of Curation] | Jambes (tissu) | +19 End, +22 PS, 7 mp5 | 31.4 % |  |

**Récompenses de quête liées au donjon** :

- [Lost Researcher's Hood](https://www.wowhead.com/forever/item=279931) (279931) — quête « Digestible Research » — Tête (tissu) — +19 Int, +16 End, soins +29 / dégâts +10 — objet de soigneur : seule la partie « dégâts » compte pour un mage
- [Slime-Resistant Shroud](https://www.wowhead.com/forever/item=279932) (279932) — quête « Essence of Seeping Slimes » — Tête (tissu) — +19 Int, +16 End, soins +29 / dégâts +10 — objet de soigneur : seule la partie « dégâts » compte pour un mage

### Images des boss

- Aucune image de boss trouvée (PNJ nouveaux : pas de page wiki illustrée, captures Wowhead inaccessibles).

## Sources (consultées le 11/12/2026)

- API d'infobulles Wowhead Forever, PNJ et objets : `https://nether.wowhead.com/forever/tooltip/npc/<ID>?locale=2` et `https://nether.wowhead.com/forever/tooltip/item/<ID>?locale=0|2`.
- Wowhead Forever, Dungeon Journal : <https://www.wowhead.com/forever/dungeon-journal> et les pages `lower-blackrock-spire`, `upper-blackrock-spire`, `scholomance`, `stratholme-live`, `stratholme-undead`, `dire-maul-east`, `dire-maul-west`, `dire-maul-north`.
- Wowhead Forever, guide des Réaux (mis à jour le 26/11/2026) : <https://www.wowhead.com/forever/guide/currency/tarnished-undermine-real-overview> (pas de liste par boss).
- Wowhead Forever, zone Blackmaw Hold : <https://www.wowhead.com/forever/zone=16554/blackmaw-hold> (« no map available »).
- wowtbc.gg, tables de butin Forever (données `page-data.json`) : <https://wowtbc.gg/warcraftforever/loot-tables/dungeons/blackmaw-hold/> et les pages `blackrock-spire-lower`, `blackrock-spire-upper`, `scholomance`, `stratholme`, `dire-maul-east`, `dire-maul-west`, `dire-maul-north`, `shaper-s-terrace`.
- Warcraft Tavern : <https://www.warcrafttavern.com/forever/guides/blackmaw-hold/> et <https://www.warcrafttavern.com/forever/guides/shapers-terrace/> (positions, ordre conseillé, mécaniques, images d'entrée et vue aérienne).
- warcraft.wiki.gg (API MediaWiki) : pages « Blackmaw Hold (instance) », « Shaper's Terrace (instance) », pages des PNJ (champ location, images), « Furnace (Blackrock Spire) », « Urok Doomhowl », « Postmaster Malown », « Jarien and Sothos », « Kormok », « Isalien », « Lord Valthalak », « Mor Grayhoof », « Ezra Grimm », pages d'instance Classic (cartes `WorldMap-*.jpg`).
- JudgeHype WoW Forever : « Donjons et raids : liste, niveaux et accès » (MAJ 09/12/2026) <https://wowforever.judgehype.com/article/donjons-et-raids-liste-niveaux-et-acces/> (noms FR « Repaire des Noiregueules », « Terrasse du Façonneur ») ; « Clés et accès aux donjons » (MAJ 13/10/2026) <https://wowforever.judgehype.com/article/cles-et-acces-aux-donjons/>.
- Recherches web (Mobalytics, Method, GameLeap, Timesaver cités dans les résultats) : seulement pour repérer les sources ; rien n'est repris d'elles sans recoupement.

