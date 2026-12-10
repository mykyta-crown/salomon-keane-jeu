# Personnage "Tim Jedusor" (mage Givre, WoW Forever, EU)

Date de la recherche : 2026-12-10. Sources principales : l'armurerie officielle Blizzard WoW Forever (données mises à jour le 2026-12-10 à 19:35 UTC) et l'armurerie tierce outof.games. Aucune donnée n'a été inventée. Quand les deux sources divergent, c'est indiqué.

## Q1. Quels sites couvrent WoW Forever (armurerie, logs, classements) ?

### Takeaway
WoW Forever a sa propre armurerie officielle chez Blizzard, avec un chemin d'URL `/forever/{region}/armory/character/{prénom-nom}` et les namespaces d'API `static-forever-eu` / `forever-eu`. Il n'y a pas de royaume dans l'URL : le jeu utilise des méga-royaumes par type de règles (ruleset). Warcraft Logs a bien un sous-domaine `forever.warcraftlogs.com`, mais il est bloqué par une vérification anti-bot. Raider.IO est lui aussi bloqué, et rien n'indique qu'il couvre Forever. L'armurerie tierce outof.games suit Forever de façon détaillée.

### Cited Findings
- WoW Forever est une version permanente distincte, sortie le 4 novembre 2026. Niveau max 60. Un « méga-royaume » par type de règles et par région (Normal, PvP, RP, RP-PvP, Hardcore plus tard). Les raids (Barrow Deeps 10j, Hyjal Summit 20j, Onyxia 40j) ont ouvert dans le monde entier le 9 décembre 2026 à 23:00 UTC. Double spécialisation dès le niveau 40. — [warcraft.wiki.gg – WoW Forever](https://warcraft.wiki.gg/wiki/WoW_Forever)
- Les personnages de Forever ont un prénom et un nom (champ `name: "Tim"`, `surname: "Jedusor"` dans le JSON de l'armurerie). « Tim Jedusor » est donc le vrai nom en jeu, avec une espace : pas besoin de variantes comme « Timjedusor ». — [Armurerie Blizzard (en-gb)](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor)
- Format d'URL de l'armurerie officielle : `worldofwarcraft.blizzard.com/{locale}/forever/{us|eu}/armory/character/prenom-nom`. Pour une recherche manuelle, choisir « Version du jeu : World of Warcraft: Forever » dans l'armurerie. — [timesaver.gg – WoW Forever Armory](https://timesaver.gg/blog/wow-forever-armory) (site de vente d'or : source commerciale, mais le format d'URL a été vérifié en direct)
- Le JSON de la page (`characterProfileInitialState`) renvoie vers `partner-eu.api.blizzard.net/GameDataService/v1/wow/item/...?namespace=static-forever-eu`, et les rendus/icônes vers `render.worldofwarcraft.com/forever-eu/...`. — [Armurerie Blizzard (en-gb)](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor)
- La recherche classique de l'armurerie (`/fr-fr/search?q=Jedusor`, région Amériques par défaut, version Retail) ne renvoie qu'un voleur Retail niveau 80 « Jedusor » sur Aegwynn, sans rapport avec Forever. — [Recherche armurerie Blizzard](https://worldofwarcraft.blizzard.com/fr-fr/search?q=Jedusor)
- outof.games tient une armurerie Forever (US et EU) : environ 1 659 000 personnages suivis et 197 852 niveaux 60 au moment de la consultation. On y trouve la recherche, l'équipement, les talents, les stats et l'historique d'équipement. — [outof.games – WoW Forever Armory](https://outof.games/realms/forever/armory/)
- `https://forever.warcraftlogs.com/` répond (HTTP 200 dans Chromium headless) mais affiche une page « Human Verification / One Quick Check ». Sans navigateur ni Chromium, la réponse est HTTP 403 avec `cf-mitigated: challenge` (Cloudflare). Le sous-domaine existe donc, mais son contenu n'a pas pu être lu. — [forever.warcraftlogs.com](https://forever.warcraftlogs.com/)

### Inferences
- L'armurerie Blizzard Forever est la source de référence pour l'équipement et les talents. outof.games est un bon complément : niveau d'objet par pièce, historique des changements d'équipement, rang dans la course au 60.
- Raider.IO repose sur le Mythique+ et les raids Retail. Comme Forever n'a pas de M+, il est peu probable qu'il y ait un score de donjon pertinent.

### Gaps
- Pas de confirmation officielle (annonce Warcraft Logs) de la couverture de Forever, ni de la liste des zones classées. Le contenu de forever.warcraftlogs.com n'a pas pu être lu.
- Archon (`archon.gg/forever`) répond HTTP 403 (anti-bot) : non vérifié.

## Q2. Identification du personnage (royaume, niveau, guilde, spé)

### Takeaway
Correspondance sans ambiguïté : **Tim Jedusor**, Humain Mage (homme), niveau 60, Alliance, région **EU**, méga-royaume **Normal**, guilde **<Under Average>**, spé Givre (12/0/39). Les autres « Jedusor » trouvés ne correspondent pas (autre région, autre classe ou bas niveau).

### Cited Findings
- Armurerie Blizzard : « Tim Jedusor 60 Human Mage ❮Under Average❯ – Normal ». Ruleset `Normal` (rulesetId 2), faction Alliance, région `eu`, dernière mise à jour 2026-12-10T19:35:15Z, `isOutdated: false`. — [Armurerie Blizzard (en-gb)](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor) ; [version fr-fr](https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor)
- outof.games : « Tim Jedusor 60 Human Mage Frost <Under Average> Alliance EU Normal ». Dernière connexion le 9 décembre 2026. Niveau 60 atteint le 7 décembre 2026 à 17:52 UTC, soit le 391 221e au monde, 211 681e en EU et 78 489e sur EU Normal. Du niveau 25 au 60 en 29 j 4 h. — [outof.games – Tim Jedusor](https://outof.games/realms/forever/character/eu/tim-jedusor/)
- Autres statistiques (outof.games) : 10 hauts faits, dont « Master Mage » (7 déc.) et « Explore Mount Hyjal » (7 déc.). 966 quêtes, 45 donjons entrés, 199 morts, 13 305 victimes. Métiers : Dépeçage 300/300, Minage 262/300, Cuisine 150, Pêche 158, Secourisme 11/75. Aucun métier de fabrication, donc aucun bonus d'enchantement ou d'artisanat personnel. — [outof.games – Tim Jedusor](https://outof.games/realms/forever/character/eu/tim-jedusor/) ; métiers confirmés par l'[Armurerie Blizzard](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor)
- Autres « Jedusor » de Forever : Tom Jédusor (Orc Mage 60, US PvP, <CrashDummies>), Ernest Jedusor (Undead Mage 35, EU PvP), Celeste Jedusor (Gnome Mage 28, EU Normal), Niimaa Jedusor (Démoniste 60, EU PvP), Tomtem Jedusorc (Chaman 60, EU PvP), ainsi que plusieurs démonistes et paladins de bas niveau. — [outof.games recherche « Jedusor »](https://outof.games/realms/forever/search/?q=Jedusor) ; [recherche « Jédusor »](https://outof.games/realms/forever/search/?q=J%C3%A9dusor)
- PvP : 0 victoire honorable, rang 0. — [Armurerie Blizzard](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor)

### Inferences
- Le personnage vient d'arriver au niveau 60 (le 7 décembre) et les raids n'ont ouvert que le 9 décembre au soir. Il est donc en phase de pré-raid : équipement de quêtes et de donjons, uniquement Rare et Inhabituel.

### Gaps
- Le méga-royaume n'a pas de « nom de serveur FR » distinct. La langue de jeu de la guilde n'a pas été vérifiée, et la page de guilde n'a pas été consultée en détail.

## Q3. Équipement actuel (emplacement par emplacement, niveau d'objet, enchantements)

### Takeaway
Niveau d'objet moyen d'environ 54,3 sur 17 emplacements (calcul personnel : l'armurerie Blizzard affiche un champ ilvl vide et outof.games affiche « 0 »). L'équipement mélange des Rares (dont 3 pièces Brume-funeste) et des Inhabituels de niveau 41 à 48. Un seul enchantement visible : « Revelation » sur l'arme. Points faibles : bottes 46, tête 48, anneau 44, trinket de furtivité.

### Cited Findings
Liste de l'armurerie Blizzard (état au 2026-12-10 19:35 UTC). Niveaux d'objet tirés de l'API d'infobulles outof.games (`/api/v2/forever/items/{id}/tooltip/?region=eu&character=tim-jedusor&slot=...`) :

| Emplacement | Objet (EN / FR) | Qualité | iLvl | Stats clés | Enchant |
|---|---|---|---|---|---|
| Tête | Red Mageweave Headband / Bandeau rouge en tisse-mage | Inhabituel | 48 | +20 Int, +19 PS | aucun visible |
| Cou | Arcane Crystal Pendant / Pendentif de cristal arcanique | Rare | 52 | +6 Int, +16 PS | — |
| Épaules | Celestial Pauldrons of Frozen Wrath / Espauliers célestes de courroux glacial (id 14316) | Inhabituel | 59 | +27 dégâts de Givre | aucun |
| Dos | Spritecaster Cape | Rare | 52 | +6 Int, +5 End, +14 PS, +6 Esp | aucun |
| Torse | Robes of the Royal Crown / Robe de la couronne royale | Rare | 60 | +12 Int, +19 End, +18 PS, +2 pénétration, +10 Esp | aucun |
| Chemise | Red Linen Shirt | Commun | — | — | — |
| Poignets | Dreadmist Bracers (Brume-funeste) | Rare | 57 | +11 Int, +10 End, +5 PS, +5 Esp | aucun |
| Mains | Dreadmist Wraps (Brume-funeste) | Rare | 59 | +9 Int, +13 End, +10 Toucher, +14 Esp | aucun |
| Taille | Dreadmist Belt (Brume-funeste) | Rare | 58 | +14 Int, +10 End, +9 PS, +1 pénétration, +9 Esp | — |
| Jambes | Ghostweave Pants / Pantalon en tisse-fantôme | Inhabituel | 58 | +26 PS, +20 Esp | aucun |
| Pieds | Black Mageweave Boots | Inhabituel | 46 | +7 Int, +11 PS | aucun |
| Doigt 1 | Songstone of Ironforge | Rare | 60 | +7 Int, +18 PS, +2 pénétration | — |
| Doigt 2 | Purified Ring / Anneau purifié (id 270081, objet propre à Forever) | Rare | 44 | +12 Int, +5 PS | — |
| Bijou 1 | Cleansed Vilebranch Icon (id 270276, Forever) | Inhabituel | 51 | +7 Crit ; +8 dégâts/soins des sorts (triplé en forêt/prairie) | — |
| Bijou 2 | Guardian Talisman / Talisman de gardien (id 1490) | Inhabituel | 50 | +9 End ; Utiliser : réduit la portée de détection des ennemis (utilitaire, pas de DPS) | — |
| Main droite | Arbiter's Blade / Lame de l'arbitre | Rare | 53 | +5 Int, +8 End, +7 Toucher | **Enchanted: Revelation** |
| Main gauche | Obsidian Bauble / Colifichet en obsidienne | Rare | 58 | +9 Int, +7 Crit, +15 PS | — |
| À distance | Felflick's Fire Flicker (baguette, id 275837, Forever) | Inhabituel | 58 | +8 PS, +1 pénétration | — |

- Sources de la liste et des stats : [Armurerie Blizzard (en-gb)](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor) et [version fr-fr](https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor). Niveaux d'objet : [outof.games – Tim Jedusor](https://outof.games/realms/forever/character/eu/tim-jedusor/) (infobulles par emplacement) et [outof.games – Guardian Talisman, iLvl 50](https://outof.games/realms/forever/item/1490-guardian-talisman/).
- Bonus du set Brume-funeste à 3/8 : (2) +8 à toutes les résistances ; (3) jusqu'à +18 dégâts et soins des sorts. — [outof.games infobulle Dreadmist Wraps](https://outof.games/realms/forever/character/eu/tim-jedusor/)
- **Différence entre les sources** : outof.games (instantané plus ancien) affiche encore aux épaules « Sorcerer Mantle of Frozen Wrath » (iLvl 41, +17 Givre) et en bijou 2 « Argent Dawn Commission » (iLvl 1). Son historique du 10 décembre indique aussi « Obsidian Bauble a remplacé Personal Spellbook » et « Argent Dawn Commission a remplacé Hyjal Postal Clasp ». L'armurerie Blizzard (19:35 UTC) montre déjà les Celestial Pauldrons (59) et le Guardian Talisman (50). Le joueur change donc d'équipement en ce moment ; il faut retenir la version Blizzard. — [outof.games](https://outof.games/realms/forever/character/eu/tim-jedusor/) ; [Armurerie Blizzard](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor)
- Stats de personnage (Blizzard) : PV 2 875, Mana 4 578, Int 243 (125 de base + 118 de l'équipement), End 119, Esp 202, puissance des sorts 266, régén. mana 157, armure 540. outof.games donne en plus : crit des sorts 6,28 %, toucher des sorts 7,7 %, résistances 8 partout. — [Armurerie Blizzard](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor) ; [outof.games](https://outof.games/realms/forever/character/eu/tim-jedusor/)

### Inferences
- Moyenne calculée : (48+52+59+52+60+57+59+58+58+46+60+44+51+50+53+58+58)/17 ≈ **54,3**. Sans le bijou utilitaire, le niveau reste à peu près le même.
- Seule l'arme est enchantée. Tête, épaules, torse, poignets, mains, jambes, pieds et dos n'ont aucun enchantement visible dans le JSON Blizzard, alors que le champ `enchantments` existe bien et est rempli pour l'arme. C'est une piste d'amélioration rapide.
- Pièces à remplacer en priorité pour un mage Givre : pieds (46), tête (48), anneau 2 (44), bijou 2 (Guardian Talisman, aucun gain de DPS).

### Gaps
- Les infobulles outof.games et le JSON Blizzard n'indiquent aucun enchantement hors de l'arme. L'effet exact de « Revelation » dans Forever n'a pas été vérifié.
- L'armurerie Blizzard n'affiche pas de niveau d'objet moyen (champ ITEMLEVEL vide).

## Q4. Talents et build

### Takeaway
Build **12/0/39** (Arcane 12, Feu 0, Givre 39), chaîne du calculateur outof.games : `0500052--053530031121331251`. Givre profond avec Fingers of Frost, Shatter 3/3, Ice Barrier, Winter's Chill 5/5, plus Arcane Concentration (Clearcasting) et Missile Barrage 2 en Arcane.

### Cited Findings
- Arcane (12) : Improved Channeling 5, Arcane Concentration 5, Missile Barrage 2. — [Armurerie Blizzard](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor) ; [outof.games](https://outof.games/realms/forever/character/eu/tim-jedusor/)
- Givre (39) : Improved Frostbolt 5, Precision 3, Ice Shards 5, Frostbite 3, Frost Channeling 3, Improved Blizzard 1, Ice Lance 1, Arctic Reach 2, Ice Block 1, Shatter 3, Improved Cone of Cold 3, Cold Snap 1, Fingers of Frost 2, Winter's Chill 5, Ice Barrier 1. — mêmes sources
- Lien calculateur : [outof.games talents mage ?build=0500052--053530031121331251](https://outof.games/realms/forever/talents/mage/?build=0500052--053530031121331251). Une page « meta builds » mage existe aussi : [outof.games/realms/forever/talents/mage/meta/](https://outof.games/realms/forever/talents/mage/meta/) (non consultée ici, à comparer).
- Descriptions des talents dans Forever (JSON Blizzard) : Precision = +6 % de chances de toucher avec tous les sorts. Missile Barrage = 20 % de chances, sur Frostbolt, Fireball, Frostfire Bolt et Arcane Wrath, d'accélérer et de rendre gratuits les prochains Missiles des Arcanes. Ice Shards = +100 % de bonus aux dégâts critiques du Givre. — [Armurerie Blizzard](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor)
- La page `/specialization` de l'armurerie Blizzard Forever renvoie une 404 : le détail des talents n'est disponible que dans le JSON de la page principale. — [URL testée](https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/tim-jedusor/specialization)

### Inferences
- Le JSON marque deux entrées `specs` comme « active: true » (Arcane 12 et Givre 39). Ce sont les points par arbre d'un même build, pas deux spécialisations duales. La présence d'un second build (double spé) n'a pas pu être vérifiée.

### Gaps
- Le build n'a pas été comparé ici aux recommandations (Icy Veins, Wowhead, meta outof.games) : c'est le rôle des autres fichiers de recherche.

## Q5. Logs, classements et scores

### Takeaway
Aucune parse, aucun classement et aucun score de donjon n'a pu être trouvé. Warcraft Logs (y compris `forever.warcraftlogs.com`) et Raider.IO bloquent l'accès automatisé. Par ailleurs, les raids Forever n'ont ouvert que le 9 décembre à 23:00 UTC, moins de 24 h avant la recherche. Il est donc très probable qu'aucun log de raid n'existe encore pour ce personnage.

### Cited Findings
- Date d'ouverture des raids : 9 décembre 2026, 23:00 UTC. — [warcraft.wiki.gg](https://warcraft.wiki.gg/wiki/WoW_Forever)
- URL bloquées (toutes testées en curl et en Chromium headless via Playwright, user-agent réaliste) :
  - `https://forever.warcraftlogs.com/` : 403 Cloudflare `cf-mitigated: challenge` en curl ; « Human Verification » en Chromium.
  - `https://www.warcraftlogs.com/search/?term=Tim%20Jedusor` et `https://fresh.warcraftlogs.com/search/?term=Jedusor` : 403 Cloudflare (« Vérification de sécurité en cours »).
  - `https://raiderio.com/search?term=Tim%20Jedusor` : 403 (« Almost there… confirming this visit is from a real person »).
  - `https://www.archon.gg/forever` : 403.
- Une recherche web (« "Jedusor" mage warcraftlogs », « forever.warcraftlogs.com … Barrow Deeps ») ne renvoie aucune page de classement Forever ni aucune page de personnage. — [Recherche web, aucun résultat pertinent]
- Le seul « classement » public trouvé est la course au 60 d'outof.games (voir Q2). outof.games indique « Dungeons entered 45 », sans score de performance. — [outof.games](https://outof.games/realms/forever/character/eu/tim-jedusor/)

### Inferences
- Pour obtenir des parses, l'utilisateur peut ouvrir lui-même dans un navigateur `https://forever.warcraftlogs.com/character/eu/…`. Le format exact de l'URL pour les noms avec prénom et nom n'est pas vérifié : passer par la recherche du site avec « Tim Jedusor ».

### Gaps
- Logs, parses, DPS et percentiles : inaccessibles (blocage anti-bot) et probablement inexistants (raids ouverts depuis moins de 24 h).
- Score de donjon : pas de système Raider.IO pour Forever identifié ; site inaccessible.
