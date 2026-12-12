# Reprise : guide du mage Tim Jedusor (WoW Forever)

État au **12 décembre 2026, vers 12:45 UTC**. Ce document sert à reprendre le travail dans une nouvelle session, sur le PC du joueur (Kikimora, où WoW est installé).

## 1. Le contexte

- **Jeu : World of Warcraft: Forever**, la branche « Classic+ » sortie le 4 novembre 2026 (niveau 60, client 1.60.x). **Ce n'est ni le retail (Midnight) ni Classic Era.** Les raids ont ouvert le 9 décembre à 23:00 UTC : Barrow Deeps (10), Hyjal Summit (20), Onyxia (40).
- **Personnage : Tim Jedusor**, Humain mage niveau 60, Alliance, EU, règles Normal, guilde &lt;Under Average&gt;.
  - Armurerie : https://worldofwarcraft.blizzard.com/fr-fr/forever/eu/armory/character/tim-jedusor
  - Armurerie tierce (souvent en retard) : https://outof.games/realms/forever/character/eu/tim-jedusor/
- **Double spé** : spé 1 **Arcanes-Feu 32/16/3** (raid et donjons), spé 2 **Givre 18/0/33** (farm, quêtes). L'armurerie le montre actuellement en Givre.
- **Le joueur parle français** : réponses en français, au tutoiement, courtes et concrètes.

## 2. L'artefact (le guide)

- **URL :** https://claude.ai/artifact/EpbAASCTS8YHnDTpaYwATM
- **Slug :** `6febcf74-7aba-426c-b58a-49009e3e9bfc` · titre « Guide mage Tim Jedusor » · **dernière version `1797078736-142c`**
- **Il est PUBLIC** : chaque republication doit passer `shared_live: "public"` et `artifact_title: "Guide mage Tim Jedusor"`. Relire la version avec `get_artifact` avant de publier.
- **Fichier source :** `reports/guide-mage-tim-jedusor.html` (≈ 1,2 Mo, un seul fichier, images en data URI car la CSP bloque les images externes). On publie avec `publish_files` (`as: index.html`).
- Toujours **committer et pousser** après une publication (branche `claude/friendly-dijkstra-kh1u1w` du dépôt `mykyta-crown/salomon-keane-jeu`).

### Structure de la page
Barre latérale (≥ 1100 px) ou barre du haut avec tiroir (mobile), suivi de la section en cours au défilement. Sections par groupe :

| Groupe | Sections (id) |
|---|---|
| En-tête | `#perso` : fiche perso (paper-doll), rendu 3D, stats, priorités |
| Aujourd'hui | `#soir` (Ce soir), `#quetes` |
| Équipement | `#plan` (Parcours), `#donjons`, `#stuff` (BiS), `#reals`, `#enchants` |
| Personnage | `#talents`, `#spe` |
| Jouer | `#jouer` (Rotations), `#logs` |
| Or et métiers | `#or`, `#minage` |
| Infos | `#versus` (Arcanes ou Givre, nouveau), `#jeu`, `#videos`, `#limites` |

### Où sont les données dans le HTML
- **Fiche perso (`#perso`)** : `const slots=[...]` (un objet par emplacement : `k`, `n`, `cur`, `i` = ilvl, `q` = qualité, `v` = p/m/o pour priorité/à améliorer/bon, `t` = prochaine cible, `b` = pré-BiS, `x` = note), `const WI={...}` (ID d'objet par emplacement, pour les infobulles), `const PR=[...]` (les 4 priorités cliquables), icônes dans `<script type="application/json" id="pdicons">`, rendu 3D en webp dans `<img class="pd-model">`. Les stats (PS ≈ 261, Int ≈ 248, crit ≈ 7 %, mana ≈ 4 650, toucher ≈ 7 %) sont écrites en dur dans `.pd-bar`. L'ilvl moyen est calculé (57,4) ; la valeur de la barre latérale est en dur (`<b>57,4</b><small>ilvl moyen`).
- **BiS** : `const MX=[['Tête',...]]` (emplacement, nom porté, ilvl, IDs cibles) et `const WM=[...]` (IDs portés).
- **Infobulles** : un seul `#tt` global, données dans `<script type="application/json" id="ttdata">` (HTML Wowhead nettoyé, clé = ID d'objet). Tout élément avec `data-tt="ID"` affiche l'infobulle.
- **Donjons** : `id="djdata"` (10 donjons, 110 boss, butin, gains calculés) et `id="djicons"`.
- **Réals** : `const buys=[...]`. **Quêtes** : `const Q=[...]`, `QI`. **Ce soir** : HTML direct dans `#soir`.

## 3. Équipement connu (armurerie du 12/12, 01:33 UTC)

| Emplacement | Porté | ID | ilvl |
|---|---|---|---|
| Tête | Masque de Brume-funeste | 16698 | 62 |
| Cou | Pendentif de cristal arcanique | 20037 | 52 |
| Épaules | Espauliers célestes de courroux glacial (Givre) ; **Mantelet nécropile 14633 (61) pour l'Arcanes-Feu**, dans les sacs | 14316 | 59 |
| Dos | Cape de l'esprit follet | 11623 | 52 |
| Torse | Robe de la couronne royale | 11924 | 60 |
| Poignets / Mains / Taille | Brume-funeste (4/8 avec le masque) | 16703 / 16705 / 16702 | 57 / 59 / 58 |
| Jambes | Pantalon en tisse-fantôme | 14144 | 58 |
| Pieds | Bottes noires en tisse-mage | 10026 | **46** |
| Bague 1 | Pierre chantante de Forgefer | 12543 | 60 |
| Bague 2 | Anneau de rumination (+1 % crit, 5 mana/5 s) | 18103 | 63 |
| Bijou 1 | Icône vilebranche purifiée | 270276 | 51 |
| Bijou 2 | Fermoir de la poste d'Hyjal (aucun dégât) | 260308 | 58 |
| Main droite | Dague sorcière (+72 PS, **pas d'enchantement visible**) | 13964 | 62 |
| Main gauche | Colifichet en obsidienne | 18316 | 58 |
| Baguette | Allumette de Gangrechique | 275837 | 58 |

Stats armurerie (en Givre) : 237 Int, 252 PS, 4 488 mana. Métiers : Dépeçage 300, Minage 263. Accès Onyxia : déjà fait.

**Ce qui n'est PAS à jour** (à récupérer en priorité) :
- Le joueur a looté des objets depuis (dont l'**Anneau de catalyste**, équipé à la place de l'Anneau de rumination, stats inconnues).
- Le contenu des **sacs** n'est visible nulle part en ligne. Sur le PC : seulement via un addon d'inventaire (Bagnon, Syndicator, Altoholic…) dans `WTF/Account/<COMPTE>/SavedVariables/` ou `WTF/Account/<COMPTE>/<Royaume>/Tim/SavedVariables/`, après un `/reload` ou une déconnexion. Sinon, captures d'écran.
- L'armurerie ne se met à jour qu'après une déconnexion complète.

## 4. Priorités actuelles (à revoir avec le nouveau loot)
1. Bijou 2 : remplacer le Fermoir par un bijou offensif (Œil de la Bête via la quête « La reddition du général Drakkisath », UBRS ; puis Analyseur de faiblesse, 125 Réals).
2. Pieds : bottes (ilvl 46). Bottes de précision de Kayser (Voone, LBRS) ou bottes nécropiles (Scholomance, bonus 2 pièces +0,5 % toucher).
3. Poser **Révélation** sur la Dague sorcière.
4. Bague 2 : Anneau de canaliste (75 Réals, +14 Int, +9 PS, +1 % toucher).
5. Toucher : ≈ 7 % pour un cap à 17 % ; priorité de stat n° 1 dans les deux spés.
- Quête « Ordres du général Drakkisath » : l'objet tombe sur le Seigneur Wyrmthalak (LBRS), à rendre au Maréchal Maxwell (Veille de Morgan), puis tuer Drakkisath (UBRS) → Œil de la Bête.

## 5. Formule d'évaluation des objets (Arcanes-Feu)
`score = PS + 0,9 × arcanes + 0,45 × feu + 0,45 × Int + 13 × toucher% + 9 × crit% + 0,5 × pénétration` (bonus de set exclus). « +7 Score de crit » = 0,5 % de crit. Gain = score de l'objet − score de l'objet porté (pour bagues et bijous : contre le plus faible des deux). Code : `outils/guide-mage/dj/score.py`.

## 6. Analyse Arcanes contre Givre (12/12)
Arcanes-Feu nettement devant : raid +23 % (moyenne) à +29 % (médiane), donjons +24 à +40 % sur les boss, égalité à Onyxia (combat long, mana). Le Givre reste pour le farm solo et la survie. Rapport : `reports/Arcanes contre Givre mage Forever.md`, notes : `research_notes/Arcanes contre Givre mage Forever/`.

## 7. Outils sauvegardés (`outils/guide-mage/`)
Les chemins dans les scripts pointent vers l'ancien dossier temporaire (`/tmp/claude-0/s/.../scratchpad/`) et vers `/home/user/salomon-keane-jeu/` : **à adapter** avant de les relancer.
- `dj/` : `score.py` (lecture d'infobulle + score), `table.py` (gains par rapport au stuff porté ; dictionnaire `W` = objets portés), `build_dj.py` (produit `djdata.json` / `djicons.json`), `bosses.json`, `front.html` (gabarit de la section Donjons), infobulles brutes `raw_it/`, icônes `ic36/`, `fam/`. Après `build_dj.py`, remplacer les noms anglais par les noms français de `id="idata"` puis réinjecter `djdata` dans la page.
- `tt/` : `san.py` (nettoie `raw/*.json` → `tt.json`), à réinjecter dans `id="ttdata"` (échapper `</`).
- `fiche-perso/build.py` : construction de la fiche perso (CSS, HTML, JS), `icons.json`, `render.webp`.
- `arcanes-givre/build_vs.py` : section `#versus`.
- `tests/*.js` : vérifications Playwright (débordement, erreurs, infobulles) : `pd.js`, `vs.js`, `shell.js`, `dj.js`, `tt.js`, `top.js`, `soir.js`…
- `armurerie/` : derniers relevés de l'armurerie (JSON).

### Sources de données qui marchent
- Infobulles FR : `https://nether.wowhead.com/forever/tooltip/item/ID?locale=2` (aussi `/npc/ID`, `/quest/ID`).
- Icônes : `https://wow.zamimg.com/images/wow/icons/large/NOM.jpg`, ou celles de l'armurerie `https://render.worldofwarcraft.com/forever-eu/icons/56/ID.jpg`.
- Armurerie : le HTML contient les IDs portés (`/wow/item/ID?namespace=static-forever-eu ... "slot":{"type":"HEAD"}`) et `characterProfileInitialState` (stats, talents).
- Logs : foreverlogs.gg (pages publiques, rendu navigateur).
- **Bloqués** : wowhead.com (recherche et pages, 403), forever.warcraftlogs.com (Cloudflare). Ne pas contourner les protections.

## 8. À faire dans la nouvelle session
1. Récupérer le nouveau loot : armurerie après déconnexion, sacs via addon ou captures, stats de l'Anneau de catalyste.
2. Comparer chaque nouvel objet avec la formule ci-dessus ; dire quoi équiper (Arcanes-Feu et Givre), garder, vendre.
3. **Refaire l'artefact à fond** : fiche perso (slots, WI, icônes, stats, ilvl, priorités), BiS (`MX`, `WM`), Ce soir et prochaines étapes, Parcours, Réals, Enchants, gains de la section Donjons, infobulles des nouveaux objets.
4. Vérifier (Playwright 1440 / 820 / 390 px, aucune erreur, pas de débordement), publier (public), committer et pousser.
