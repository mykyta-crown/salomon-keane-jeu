# Route de Minage 262 → 300 puis farm Thorium lourd au Mont Hyjal (WoW Forever, Mage humain 60, Alliance EU)

Recherche du 10/12/2026. Contexte : WoW Forever (branche « Classic+ », patch 1.60.1, lancée le 04/11/2026). Personnage : Minage 262, Dépeçage 300.

Conventions :
- **[Forever]** = affirmé par une source dédiée à WoW Forever.
- **[Classic — à vérifier]** = connaissance Classic, sans source Forever trouvée. À confirmer en jeu.
- Coordonnées recopiées telles que les sources les donnent. Les noms anglais sont entre parenthèses. Si un nom français n'apparaît dans aucune source FR consultée, il est marqué « (nom FR non vérifié) ».

Sources consultées (date de la page) :
- JudgeHype, *Minage de 1 à 300 : progression et zones*, créée et mise à jour le 29/10/2026 — https://wowforever.judgehype.com/article/minage-de-1-a-300-progression-et-zones/
- JudgeHype, *Zones de Minage : minerais et compétence requise*, mise à jour le 18/11/2026 — https://wowforever.judgehype.com/article/zones-de-minage-minerais-et-competence-requise/
- JudgeHype, *Maîtres de Minage*, 29/10/2026 — https://wowforever.judgehype.com/article/maitres-de-minage-lieux-et-niveaux-de-competence/
- JudgeHype, *Recettes de Minage*, mise à jour le 23/11/2026 — https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/
- JudgeHype, *Minage : pioches, bonus et campements*, mise à jour le 02/11/2026 — https://wowforever.judgehype.com/article/minage-pioches-bonus-et-campements/
- Wowhead Forever, *Mining Overview & Leveling* (Nodge), mis à jour le 2026/12/08. Le corps de la page s'affiche avec Chromium headless (Playwright + /usr/bin/google-chrome) — https://www.wowhead.com/forever/guide/professions/mining/overview-leveling
- Method.gg, *Mining & Ore Farming Routes in WoW Forever* (non daté dans le HTML) — https://www.method.gg/wow-forever/mining-and-ore-farming-routes-in-wow-forever-best-mithril-thorium-and-heavy-thorium-farming-routes
- Method.gg, *Mining in WoW Forever: 1-300 Leveling Guide* (non daté) — https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers
- wow-professions.com, *WoW Forever Mining Leveling Guide 1-300* (non daté) — https://www.wow-professions.com/forever/mining-leveling-guide
- wow-professions.com, *WoW Forever Mining: New Ores, Bars and Camp Items* (non daté) — https://www.wow-professions.com/forever/mining-changes
- ForeverStacks, *Thorium mining across Mount Hyjal* (non daté) — https://foreverstacks.com/farm/thorium-mining-across-mount-hyjal/
- timesaver.gg, *WoW Forever Mining Leveling Guide 1–300* (« data as of December 10, 2026 »). Site commercial (vente d'or et de leveling) — https://timesaver.gg/tools/wow-forever/professions/mining
- guided.news, *WoW Forever Mining 1–300* (mis à jour le 07/11/2026) — https://guided.news/en/guides/wow-forever-mining-1-225-ore-routes-trainers-smelting/
- leprestore.com, *How to Get to Mount Hyjal in WoW Forever* (publié le 24/11/2026). Site commercial (boost) — https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-how-to-get-to-mount-hyjal/
- magicgameworld.com, *How to Reach Mount Hyjal in WoW Forever* (publié le 12/11/2026, modifié le 07/12/2026) — https://www.magicgameworld.com/?p=149425

Pages inaccessibles ou non consultées :
- warcraft.wiki.gg (*Forever_mining_techniques*) : HTTP 403 avec curl.
- icy-veins.com (*wow-forever/mining-leveling-guide*) : HTTP 403.
- conquestcapped.com (*how-to-get-to-mount-hyjal*) : HTTP 403.
- wowhead.com/forever/search (recherche de l'objet Heavy Thorium Vein pour ses coordonnées) : HTTP 403 avec curl. Pas réessayé avec Playwright.
- wow-professions.com/forever/mining-guide : 404 (mauvaise URL, la bonne est *mining-leveling-guide*).
- Warcraft Tavern, outof.games : pas consultés, faute de budget d'appels. Aucun résultat de recherche ne les montrait avec du contenu Forever chiffré sur le thorium.
- Les cartes de route (wow-professions, Method, timesaver) sont des **images ou cartes interactives**. Leur texte ne contient **aucune coordonnée de filon**.

---

## 1. Seuils, couleurs et gains de compétence de 262 à 300 (quels nœuds miner)

### Takeaway
À 262, le Petit filon de thorium reste **orange (point garanti) jusqu'à 270**, puis jaune. Le Riche filon de thorium (275) reste **orange jusqu'à 299**. C'est la cible n°1 de 275 à 300. Vrai-argent et Sombrefer sont jaunes de 255 à 295. Le mithril est vert et devient gris à 275. On gagne au maximum un point par nœud.

### Cited Findings
- Seuils d'extraction Forever : Gisement de vrai-argent (Truesilver Deposit) 230, Gisement de sombrefer (Dark Iron Deposit) 230, Petit filon de thorium (Small Thorium Vein) 245, Riche filon de thorium (Rich Thorium Vein) 275 — [JudgeHype Zones, 18/11/2026](https://wowforever.judgehype.com/article/zones-de-minage-minerais-et-competence-requise/)
- Paliers de couleur (orange / jaune / vert / gris) dans Forever : Mithril 175/200/240/275, Vrai-argent 230/255/295, Sombrefer 230/255/295, Petit filon de thorium 245/270, Riche filon de thorium 275, Filon de thorium lourd (Heavy Thorium Vein) 300 — [Method.gg leveling guide](https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers) ; mêmes valeurs dans le tableau de [Wowhead Forever, 08/12/2026](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- « the chance of a level-up has been tweaked so that it changes from yellow to green slightly later » dans Forever (par rapport à Classic) — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- « you can only gain one Mining level per node » — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- « The 265-275 Challenge » : ces points sont le deuxième passage difficile. Les petits filons sont dispersés entre mithril et riche thorium, que l'on ne peut pas encore miner. « gains from Small Thorium Veins are still good all the way and Mithril remains green until 275 » — [Method.gg leveling guide](https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers)
- 245–275 : mélange petits filons de thorium et mithril. 275–300 : mélange petits et riches filons de thorium — [Method.gg leveling guide](https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers)
- « Rich Thorium remains orange through 299, making it the most dependable target for the final stretch » — [guided.news, 07/11/2026](https://guided.news/en/guides/wow-forever-mining-1-225-ore-routes-trainers-smelting/)
- Un bonus de compétence (équipement ou enchantement) peut aider à franchir un seuil, mais « ne transforme pas un petit gisement en riche filon » et ne remplace pas les points de base — [JudgeHype Progression, 29/10/2026](https://wowforever.judgehype.com/article/minage-de-1-a-300-progression-et-zones/)
- Bonus Forever : Cape de mineur (Miner's Cape) +2, Lampe de mine crépusculaire (Twilight Mine Light) +4, Casque de mineur gobelin (Goblin Mining Helmet) +5 (mailles, Ingénierie 205), Ench. gants Minage +2, Ench. gants Minage avancé +5 — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling) ; [JudgeHype Pioches & bonus, 02/11/2026](https://wowforever.judgehype.com/article/minage-pioches-bonus-et-campements/). Le casque de mineur gobelin est en mailles, donc inutilisable par un mage.
- Talent d'Héritage « Working Overtime » (5 rangs) : +4 % de chance de gagner un point en métier — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- Les Pierres denses, les gemmes et les matériaux « Scarce » viennent en plus. Pitchblende (Pechblende) : sur Small/Rich/Heavy Thorium, Truesilver et Dark Iron — [wow-professions Mining changes](https://www.wow-professions.com/forever/mining-changes). Wowhead juge cela « likely … but unconfirmed » — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling). Un commentaire Wowhead (13/10/2026) parle de trois paliers : pyrite (nœuds 1-150), bauxite (150-225), pitchblende (225+).

### Inferences
- 262 → 270 : chaque Petit filon de thorium donne 1 point (orange), donc **~8 nœuds**. Vrai-argent et sombrefer (jaunes) et le mithril (vert) donnent des points en plus, mais pas à chaque fois.
- 270 → 275 : le petit filon passe jaune. Prévoir plus que 5 nœuds. C'est le « 265-275 challenge » de Method.
- 275 → 300 : **~25 Riches filons de thorium** suffisent en théorie (1 point garanti chacun). Les petits filons jaunes complètent.
- Un bonus de +5 (enchantement de gants avancé) **ne permet pas** de miner un riche filon à 270 en contournant le seuil de 275. JudgeHype dit qu'un bonus aide à franchir un seuil de récolte, mais Classic et Forever ne détaillent pas le cas précis. **[à vérifier en jeu]**

### Gaps
- Aucune source ne donne de nombre de nœuds ou de temps par segment dans Forever. Les estimations ci-dessus sont déduites des couleurs.
- Les paliers vert et gris du Petit filon (au-delà de 270) ne sont pas publiés dans Forever. En Classic, c'était 295/320 **[Classic — à vérifier]**.

---

## 2. Zones et boucles 262 → 275 et 275 → 300 (noms FR/EN, points de vol, coordonnées)

### Takeaway
Les sources Forever s'accordent sur le **Berceau-de-l'Hiver (Winterspring)** : petits et riches filons au même endroit, point de vol à Long-guet (Everlook), et sur la route du Mont Hyjal. Alternatives : le **Cratère d'Un'Goro** (petits filons au nord et au sud, riches à l'ouest), les **Steppes Ardentes** (mithril, sombrefer, petits et riches filons), les **Maleterres de l'Est** et **Gangrebois** (jusqu'à 275). **Aucune source ne publie de coordonnées de filons** : les routes existent seulement sous forme de cartes.

### Cited Findings
- Le guide JudgeHype reprend des cartes Classic qui « ne dessinent pas tous les nouveaux gisements de Forever » — [JudgeHype Progression](https://wowforever.judgehype.com/article/minage-de-1-a-300-progression-et-zones/)
- JudgeHype, 245–275 : Terres foudroyées (Blasted Lands) et Gangrebois (Felwood). 275–300 : Berceau-de-l'Hiver (Winterspring), Cratère d'Un'Goro (Un'Goro Crater), Maleterres de l'Est (Eastern Plaguelands), Steppes Ardentes (Burning Steppes) — [JudgeHype Progression](https://wowforever.judgehype.com/article/minage-de-1-a-300-progression-et-zones/)
- Zones Forever avec Riche filon de thorium (275) selon JudgeHype : Azshara, Berceau-de-l'Hiver, Cratère d'Un'Goro, Maleterres de l'Est, Maleterres de l'Ouest, Steppes Ardentes. Hache-tripes (Dire Maul) est donné comme « Classic, à confirmer ». Petits filons aussi en Féralas, Gangrebois, Silithus, Tanaris, Gorge des Vents brûlants (Searing Gorge), Hinterlands, Terres foudroyées. JudgeHype ne cite pas le Mont Hyjal dans ce tableau. Il ajoute seulement que le Heavy Thorium Vein existe dans les données mais que ses points d'apparition sont trop peu renseignés pour une tournée vérifiée — [JudgeHype Zones, 18/11/2026](https://wowforever.judgehype.com/article/zones-de-minage-minerais-et-competence-requise/)
- Wowhead Forever donne le Rich Thorium Vein en Azshara, Blackrock Spire, Burning Steppes, Dire Maul, Eastern Plaguelands, Un'Goro Crater, Western Plaguelands, Winterspring — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling). **Contradiction** : Method.gg place aussi des Rich Thorium au Mont Hyjal — [Method.gg Routes](https://www.method.gg/wow-forever/mining-and-ore-farming-routes-in-wow-forever-best-mithril-thorium-and-heavy-thorium-farming-routes)
- timesaver (zones classées par nombre de nœuds, données Wowhead, au 10/12/2026) : Small Thorium Vein en Winterspring, Swamp of Sorrows, Blasted Lands ; Rich Thorium Vein en Winterspring, Azshara. Pour l'Alliance comme pour la Horde — [timesaver](https://timesaver.gg/tools/wow-forever/professions/mining). **Douteux** : le Marais des Chagrins (Swamp of Sorrows) n'a pas de thorium selon JudgeHype (vrai-argent au maximum) ni selon la liste Wowhead.
- guided.news : 245–275 au Berceau-de-l'Hiver (« strongest all-purpose choice »), en longeant les parois montagneuses et le relief extérieur plutôt que le centre ouvert. Alternatives : Swamp of Sorrows, Blasted Lands, Felwood. 275–300 : « Prioritize the rocky perimeter and accessible caves in Winterspring or Azshara », puis Eastern Plaguelands et Un'Goro en alternative — [guided.news](https://guided.news/en/guides/wow-forever-mining-1-225-ore-routes-trainers-smelting/)
- Method : « Thorium leveling is typically done in Un'Goro Crater, Burning Steppes, or Felwood (up to 275) ». Un'Goro a deux zones de petits filons (nord et sud), quelques filons sur le bord est pour passer de l'une à l'autre, et quelques riches filons à l'ouest. Burning Steppes : « Mithril Deposits, Dark Iron Deposits, Small Thorium Veins, and Rich Thorium Veins. A lap around the zone can gather all of them » — [Method.gg leveling guide](https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers)
- wow-professions, 245–275 : Un'Goro Crater, Blasted Lands, Felwood. Il y a 2 à 3 filons dans deux grottes. Garrison Armory (Gangrebois) : « Alliance players can't mine inside the Garrison Armory! » Jaedenar : la petite grotte a en général 2 filons, éviter les deux autres dont Shadow Hold — [wow-professions leveling](https://www.wow-professions.com/forever/mining-leveling-guide)
- wow-professions, 275–300 : Un'Goro Crater, Eastern Plaguelands, Winterspring, **Darkwhisper Gorge** (nom FR non vérifié), Burning Steppes. Darkwhisper Gorge : « A lot of elites patrol this gorge… Sometimes you have to kill 1 or 2 ». Une zone pleine d'élites niv. 57-58. Quête *Shroud of the Winter Wilds* à Long-guet (Everlook) : 3 × Potion of Winterspring Shrouding qui réduisent le rayon d'aggro. Quête d'environ 10 minutes et répétable — [wow-professions leveling](https://www.wow-professions.com/forever/mining-leveling-guide)
- Quête *Shroud of the Winter Wilds* : donneuse Evie Whirlbrew à Long-guet, **60.8, 37.8**, niveau 55. La potion dure 10 min et ne marche qu'au Berceau-de-l'Hiver, pas au Mont Hyjal — [leprestore, 24/11/2026](https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-how-to-get-to-mount-hyjal/)
- Mont Hyjal : seul accès par la route au sud de Long-guet, à travers Darkwhisper Gorge — [leprestore](https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-how-to-get-to-mount-hyjal/) ; [magicgameworld, 12/11/2026, modifié le 07/12/2026](https://www.magicgameworld.com/?p=149425)
- Points de vol du Mont Hyjal (Alliance et Horde) : Contreforts souillés / Tainted Foothills (Bluebell) **55.1, 82.5** et Sommet d'Éternité / Summit of Eternity **68.6, 44.1** (carte du Mont Hyjal) — [magicgameworld](https://www.magicgameworld.com/?p=149425). leprestore donne « 55, 83 » et « 69, 44 (flight node) » : Tainted Foothills relié à Everlook et au Summit, Summit relié seulement à Tainted Foothills. Retour : Summit → Tainted Foothills → Everlook — [leprestore](https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-how-to-get-to-mount-hyjal/). Le nom FR « Sommet d'Éternité » apparaît chez [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/). « Contreforts souillés » n'est pas vérifié.

### Inferences — route proposée (synthèse, à vérifier en jeu)
1. **262 → 275 : Berceau-de-l'Hiver (Winterspring).** Voler à Long-guet (Everlook). Faire une boucle sur le relief extérieur (guided.news) et miner petits filons et vrai-argent. Le mithril est vert. Alternative si la zone est trop fréquentée : Cratère d'Un'Goro (nord et sud, bord est) ou Gangrebois (petite grotte de Jaedenar, sans entrer dans la Garrison Armory).
2. **275 → 300 : rester au Berceau-de-l'Hiver**, ajouter les riches filons et les grottes accessibles. Puis **Darkwhisper Gorge**, sur le chemin du Mont Hyjal, pleine de riches filons mais avec élites 57-58 (wow-professions). Pour un mage Givre 60 : Nova de givre et Transfert (Blink) suffisent sans doute **[inférence]**. La potion de *Shroud* aide.
3. Alternative Royaumes de l'Est : **Steppes Ardentes (Burning Steppes)** en une seule boucle. Elle combine sombrefer et vrai-argent (jaunes jusqu'à 295), petits filons et riches filons.
4. Points de vol Alliance **[Classic — à vérifier dans Forever]** : Long-guet (Everlook) au Berceau-de-l'Hiver ; Refuge des Marshal (Marshal's Refuge) à Un'Goro ; Veille de Morgan (Morgan's Vigil) aux Steppes Ardentes ; Chapelle de l'Espoir de la Lumière (Light's Hope Chapel) aux Maleterres de l'Est ; Clairière de Griffebranche (Talonbranch Glade) à Gangrebois. Le mage a aussi ses téléportations Hurlevent, Forgefer et Darnassus **[Classic]**.

### Gaps
- **Aucune coordonnée de filon ni de boucle (/way) pour 262-300** dans les sources Forever lues. Les tracés de wow-professions, Method et timesaver sont des cartes graphiques. Pour une boucle précise, il faut ouvrir ces cartes dans un navigateur, ou la carte de l'objet Heavy/Rich Thorium sur Wowhead Forever (bloquée en 403 avec curl).
- Le nombre de filons au Berceau-de-l'Hiver par rapport à Un'Goro dans Forever n'est pas chiffré, à part le classement de timesaver.
- Pas de nom FR vérifié pour Darkwhisper Gorge, Tainted Foothills, Mourning's Rest, Dae'Gun, Cradle of Tranquility (contenu Forever ou non traduit dans les sources FR).

---

## 3. Fonte : où fondre et la fonte donne-t-elle des points ?

### Takeaway
**Non, aucune fonte ne fait monter de 262 à 300.** La Fonte du thorium est grise dès son apprentissage (250). La Fonte d'azerothium (275) est grise dès l'apprentissage. La Fonte de thorium lourd s'apprend à 300 et ne peut donc plus faire monter. Elle demande la **Fonderie en fusion (Molten Foundry)**, un objet de campement de Minage 300, et non une forge.

### Cited Findings
- Fonte du thorium (Smelt Thorium) : apprise à 250, « recette grise dès l'apprentissage », forge — [JudgeHype Recettes, 23/11/2026](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/) ; Wowhead la donne grise à 250 — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- Fonte d'azerothium (Smelt Azerothium) : Minage 275, 2 × Pechblende (Pitchblende) + 1 × Charbon (Coal) → 1 Barre d'azerothium, forge, maîtres de Minage, « grise à 275, dès son apprentissage » — [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/)
- Fonte de thorium lourd (Smelt Heavy Thorium) : Minage 300, 1 × Minerai de thorium lourd → 1 Barre de thorium lourd, installation **Fonderie en fusion**, maîtres de Minage. « ce n'est donc pas une étape pour terminer un parcours de 275 à 300 » — [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/) ; idem chez [wow-professions Mining changes](https://www.wow-professions.com/forever/mining-changes) (« Smelt Heavy Thorium needs a Molten Foundry, and the only one I know of is the Mining camp item »).
- « Past level 185, the only way to level is by mining » — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- **Au Mont Hyjal, la forge du Sommet d'Éternité sert aux fontes ordinaires** — [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/)
- Fonderie en fusion : Minage 300. Composants : 5 × Barre de thorium, 2 × Pierre dense, 1 × Barre de vrai-argent. Elle demande un feu de camp proche et partage une **recharge d'une heure** avec les autres installations. Elle garde le bonus de la Magnétite — [JudgeHype Pioches & campements](https://wowforever.judgehype.com/article/minage-pioches-bonus-et-campements/)
- Source du plan de la Fonderie en fusion : **contradiction**. JudgeHype : « Le moyen d'obtention exact du plan reste à confirmer » (02/11/2026). Wowhead (08/12/2026) et wow-professions donnent « Drop: Ambassador Flamelash (Blackrock Depths) » (Ambassadeur Flamelash, Profondeurs de Rochenoire) — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling) ; [wow-professions](https://www.wow-professions.com/forever/mining-changes)
- Fonte du sombrefer : 8 × Minerai de sombrefer, Forge noire des Profondeurs de Rochenoire uniquement. Apprentissage traditionnel à 230 auprès du fantôme de la salle des Sept, « reste à confirmer en jeu dans Forever » — [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/)
- Barre de légionite (Legionite Bar) : transmutation d'Alchimie à partir d'une Barre de thorium lourd et d'un Gangrecristal (Fel Crystal). Elle ne s'apprend pas en Minage — [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/)

### Inferences
- De 262 à 300, il vaut mieux **ne pas fondre le thorium pour la compétence**. On ne le fond que si la barre se vend plus cher que le minerai (voir les prix HV dans `farm_or_metiers.md`).
- À 300, pour fondre le Thorium lourd : poser un feu de camp au Mont Hyjal et la Fonderie en fusion (5 barres de thorium, 2 pierres denses, 1 barre de vrai-argent). Il faut d'abord avoir le plan, peut-être par Flamelash en BRD.

### Gaps
- Pas de confirmation en jeu de la source du plan de la Fonderie en fusion. JudgeHype n'a pas mis à jour ce point après le 02/11/2026.

---

## 4. Maître de Minage : faut-il passer « Artisan » et apprendre les nouvelles fontes ?

### Takeaway
Dans Forever, **Artisan (plafond 300) s'apprend dès 200**. À 262, le personnage l'a donc forcément déjà (il a dépassé 225). **Aucun maître n'est requis pour aller de 262 à 300.** En revanche, il faut passer chez un maître à **275** pour la Fonte d'azerothium et à **300** pour la Fonte de thorium lourd. Maîtres Alliance les plus pratiques : Gelman Stonehand (Hurlevent) et Geofram Bouldertoe (Forgefer).

### Cited Findings
- Rangs : Apprenti 75 ; Compagnon 150 (Minage 50) ; Expert 225 (Minage 125) ; **Artisan 300 (Minage 200)** — [JudgeHype Maîtres, 29/10/2026](https://wowforever.judgehype.com/article/maitres-de-minage-lieux-et-niveaux-de-competence/) ; même chose chez [Method.gg](https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers) et [guided.news](https://guided.news/en/guides/wow-forever-mining-1-225-ore-routes-trainers-smelting/)
- Coût : 5 po 55 pa pour les 4 rangs (Apprenti 10 pc, Compagnon 5 pa, Expert 50 pa, **Artisan 5 po**) — [timesaver](https://timesaver.gg/tools/wow-forever/professions/mining)
- Maîtres Alliance (tous rangs), coordonnées JudgeHype : Gelman Stonehand, Hurlevent, Quartier des nains `/way 59 37.6` ; Geofram Bouldertoe, Forgefer, La Grande Forge `/way 50.6 26` ; Brock Stoneseeker, Loch Modan, Thelsamar `/way 37.2 46.8` ; Dank Drizzlecut, Dun Morogh, Carrière de Gol'Bolar `/way 69.2 55.4` ; Yarr Hammerstone, Dépôt de Grillacier `/way 50 50.4` ; Kurdram Stonehammer, Sombrivage, Auberdine `/way 38.2 41` ; Matt Johnson, Bois de la Pénombre, Sombre-comté `/way 74 49.6` — [JudgeHype Maîtres](https://wowforever.judgehype.com/article/maitres-de-minage-lieux-et-niveaux-de-competence/)
- Maîtres neutres : Pikkle, Tanaris, Gadgetzan `/way 51 28` ; Grungle, Rives claires (Riverglades, Powderfuse Port) `/way 77.6 51.8` ; Messana Vent-de-Crête (Crestwind), Shen'dar, île de Zéphras `/way 44.8 44.4` ; Halavuul Combevent (Cragwind), Valanaar `/way 65.4 80.4` — [JudgeHype Maîtres](https://wowforever.judgehype.com/article/maitres-de-minage-lieux-et-niveaux-de-competence/)
- Petites différences de coordonnées : Wowhead donne Geofram `/way 50.4, 26`, Yarr `/way 50, 50.2` — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling). Method donne `/tway #1455 50.6 27.2` (Geofram) et `/tway #1453 59.0 37.8` (Gelman) — [Method.gg](https://www.method.gg/wow-forever/mining-in-wow-forever-leveling-guide-mining-items-enchants-trainers). timesaver donne Gelman `/way 59.2 37.8` et Geofram `/way 50.2 26.1`. timesaver classe aussi Matt Johnson « Both factions » alors que JudgeHype le range côté Alliance — [timesaver](https://timesaver.gg/tools/wow-forever/professions/mining)
- Fonte d'azerothium et Fonte de thorium lourd : « You can learn both smelts from any Mining trainer » — [wow-professions Mining changes](https://www.wow-professions.com/forever/mining-changes) ; source « Trainer » — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)

### Inferences
- Le passage « Artisan à 275+ » de la question ne correspond pas aux règles de Forever. Le seul passage utile chez le maître est à **275 (Azerothium)** puis à **300 (Thorium lourd)**. Pour un mage Alliance : téléportation Hurlevent, puis Gelman Stonehand `/way 59 37.6`.

### Gaps
- Prix d'apprentissage des fontes d'azerothium et de thorium lourd non trouvés.

---

## 5. Mont Hyjal à 275/300 : boucle Thorium lourd, sous-produits, risque de ban

### Takeaway
Le Mont Hyjal (niveau 60) n'a que **deux types de nœuds : Riche filon de thorium (275) et Filon de thorium lourd (300)**, mélangés dans toute la zone (Method). Le Thorium lourd se trouve surtout dans la **zone tenue par le Fléau** (commentaire Wowhead). ForeverStacks donne une boucle sur toute la zone à partir de `/way Mount Hyjal 45.0 50.0` (« Approximate area ») et annonce 70-80 po/h. Ne **jamais changer de couche (layer) sur un même nœud** : des joueurs disent avoir été bannis pour ça.

### Cited Findings
- « Mount Hyjal is the only zone where you can find Heavy Thorium Veins, alongside Rich Thorium Veins. These two are the only ore deposit types in Mount Hyjal, so you need at least 275 mining to mine there at all, and you need full 300 for Heavy Thorium. The two are mixed throughout the zone. » — [Method.gg Routes](https://www.method.gg/wow-forever/mining-and-ore-farming-routes-in-wow-forever-best-mithril-thorium-and-heavy-thorium-farming-routes)
- Secteurs selon Method (mêmes sources) : parties du début de zone « relatively safe » pour une balade tranquille. **Mourning's Rest** : beaucoup de mobs, et les Fleshflayer Raveners infligent une maladie qui ralentit (« may require a class that can cure disease »). **Cradle of Tranquility** : peu de mobs hostiles mais peu de filons. **Dae'Gun** : Doomguards en patrouille et un rare, Legion Hulk. Le flanc sud est calme, et traverser le centre plein de démons est « an acceptable risk ». Risque d'affluence : la zone « may become weaker over time » — [Method.gg Routes](https://www.method.gg/wow-forever/mining-and-ore-farming-routes-in-wow-forever-best-mithril-thorium-and-heavy-thorium-farming-routes)
- « Heavy Throrium ore is currently in the undead/scourge area of Mount Hyjal. Its the same look of an RTV, but itll have a greenish fel smoke surrounding it. I havent found HT in any other UD zone like EPL/WPL. » — commentaire de joueur (Instaggibed87, 13/10/2026, probablement en bêta) sur [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- Heavy Thorium Vein : « a rare spawn in Mount Hyjal. It looks like a Rich Thorium Vein with green fel smoke around it » — [wow-professions Mining changes](https://www.wow-professions.com/forever/mining-changes)
- Butin du Heavy Thorium Vein (Wowhead Forever) : Heavy Thorium Ore, Dense Stone, gemmes **Torbernite** et **Fel Crystal (Gangrecristal)**. Butin du Rich Thorium Vein : Thorium Ore, Dense Stone, Star Ruby, Blue Sapphire, Large Opal, **Arcane Crystal**, Huge Emerald, Azerothian Diamond — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling)
- Taux par récolte de Rich Thorium Vein (timesaver, d'après les données Wowhead) : Thorium Ore 100 %, Dense Stone 40 % ×2, **Arcane Crystal 2,9 %**, Huge Emerald 0,8 %, Large Opal 0,8 %, Azerothian Diamond 0,8 %, Star Ruby 0,7 %, Blue Sapphire 0,7 % — [timesaver](https://timesaver.gg/tools/wow-forever/professions/mining)
- ForeverStacks : `/way Mount Hyjal 45.0 50.0` ; « Map accuracy: Approximate area » ; « A zone-wide Mining lap. Hyjal has no published coordinates, so the ring covers the zone. » ; « Timed laps with one layer change made 70 to 80 gold an hour, helped by 2 Arcane Crystals and 2 Fel Crystals » ; Arcane Crystal et Fel Crystal « about 15g each; luck » ; à farmer aussi : Thorium Ore, Dense Stone, Star Ruby, Azerothian Diamond ; herboristes sur Hyjal : 30-50 po/h. La commande /way demande l'addon TomTom — [ForeverStacks](https://foreverstacks.com/farm/thorium-mining-across-mount-hyjal/)
- **Avertissement ban** : « Change layer between laps, but never hop layers on one node: players report bans for it. Take the Legacy talent Bountiful Harvest. » — [ForeverStacks](https://foreverstacks.com/farm/thorium-mining-across-mount-hyjal/). Bountiful Harvest (5 rangs) : +20 % de matériaux Scarce en Minage, Herboristerie et Dépeçage — [Wowhead Forever](https://www.wowhead.com/forever/guide/professions/mining/overview-leveling). JudgeHype précise : pas un « doublement garanti de tous les minerais d'un filon » — [JudgeHype Pioches & campements](https://wowforever.judgehype.com/article/minage-pioches-bonus-et-campements/)
- Accès et points de vol : voir section 2 (Long-guet → Darkwhisper Gorge → Tainted Foothills 55.1, 82.5 → Sommet d'Éternité 68.6, 44.1). Pas de portail de mage standard vers le Mont Hyjal (résumé de recherche web, sans page primaire lue). Forge du Sommet d'Éternité pour les fontes ordinaires — [JudgeHype Recettes](https://wowforever.judgehype.com/article/recettes-de-minage-fonte-des-minerais-et-composants/)
- Le raid Hyjal Summit (20 joueurs) a sa première vague prévue le **09/12/2026**, d'où une probable hausse d'affluence dans la zone — [leprestore](https://leprestore.com/guides/world-of-warcraft-forever/wow-forever-how-to-get-to-mount-hyjal/)

### Inferences
- Le Mont Hyjal est **utilisable dès 275** : les riches filons y sont orange jusqu'à 299. On peut donc y finir 275 → 300 tout en farmant. Ensuite on récolte aussi le Thorium lourd, qui donne Torbernite et Fel Crystal. C'est l'enchaînement le plus logique depuis le Berceau-de-l'Hiver.
- Pour un mage Givre, Mourning's Rest pose problème : le mage ne peut pas guérir les maladies (Classic). Mieux vaut commencer par les secteurs du début de zone, puis le flanc sud de Dae'Gun **[inférence]**.
- Le « 70-80 po/h » de ForeverStacks dépend des procs (2 Arcane + 2 Fel Crystal) et la méthode n'est pas décrite. C'est un **chiffre indicatif** sur un échantillon inconnu.
- Changer de couche : le faire **entre deux tours**, jamais au milieu de la récolte d'un nœud.

### Gaps
- **Aucune coordonnée de nœud ni de chemin de boucle au Mont Hyjal** (ForeverStacks : « Hyjal has no published coordinates »). `/way 45.0 50.0` n'est qu'un centre de zone approximatif.
- Pas de taux de drop publié pour Torbernite et Fel Crystal sur le Heavy Thorium Vein, ni pour le Heavy Thorium Vein lui-même.
- Pas de confirmation officielle de Blizzard sur les bans liés au changement de couche. C'est un témoignage de joueurs rapporté par ForeverStacks.
- Pas de nom français vérifié pour « Heavy Thorium Vein » (JudgeHype le laisse en anglais). « Filon de thorium lourd » est une traduction proposée, pas le nom officiel.
