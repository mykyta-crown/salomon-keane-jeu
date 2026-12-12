import base64, re
P = '/home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html'
D = '/tmp/claude-0/s/233639358346/scratchpad/vs/'
s = open(P).read()
assert 'id="versus"' not in s

def uri(n):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(D + n + '.jpg', 'rb').read()).decode()

ICO = {'spell_frost_frostbolt02': uri('spell_frost_frostbolt02'), 'spell_nature_starfall': uri('spell_nature_starfall'),
       'spell_fire_flamebolt': uri('spell_fire_flamebolt')}

def pct(a, b):
    v = round((a - b) / b * 100)
    return ('+' if v > 0 else '−' if v < 0 else '±') + str(abs(v)) + ' %'

def duel(rows, mx, unit_note):
    out = []
    for lab, sub, a, f, na, nf in rows:
        weak = nf is not None and nf < 5
        g = pct(a, f)
        win = 'a' if a > f * 1.03 else 'f' if f > a * 1.03 else 'e'
        out.append(f'''<div class="vs-row{' weak' if weak else ''}">
<div class="vs-lab"><b>{lab}</b><span>{sub}</span></div>
<div class="vs-bars"><div class="vs-b a"><i style="width:{a/mx*100:.1f}%"></i><span>{a}</span></div><div class="vs-b f"><i style="width:{f/mx*100:.1f}%"></i><span>{f}</span></div></div>
<div class="vs-gap {win}">{g}{'<small>peu de parses</small>' if weak else ''}</div></div>''')
    return ''.join(out)

RAID = [
    ('Tous les boss', 'médiane · 166 parses Arcanes / 61 Givre', 490, 381, 166, 61),
    ('Bandalar', 'Hyjal Summit · 28 / 13 parses', 811, 670, 28, 13),
    ('Old Gloomlurker', 'Hyjal Summit · 25 / 8', 514, 371, 25, 8),
    ('Ancient of Decay', 'Hyjal Summit · 17 / 4', 483, 323, 17, 4),
    ('Gharalis', 'Hyjal Summit · 11 / 6', 599, 296, 11, 6),
    ('Chillhowl', 'Barrow Deeps · 22 / 4', 361, 266, 22, 4),
    ('Amethrax', 'Barrow Deeps · 10 / 3', 488, 348, 10, 3),
    ('Elder Tangleclaw', 'Barrow Deeps · 6 / 3', 417, 351, 6, 3),
    ('Onyxia', 'combat de 13 min · 27 / 15', 332, 377, 27, 15),
]
DJ = [
    ('Ton niveau d’objet', 'ilvl 54-59, médiane, 5 donjons · 85 / 59', 470, 306, 85, 59),
    ('Pic Rochenoire sup.', 'UBRS · moyenne', 473, 381, None, None),
    ('Scholomance', 'moyenne', 460, 329, None, None),
    ('Stratholme, morts', 'moyenne', 403, 316, None, None),
    ('Stratholme, vivants', 'moyenne', 366, 292, None, None),
    ('Pic Rochenoire inf.', 'LBRS · un seul Givre pèse lourd', 423, 430, None, None),
]

def ranks(n, marks):
    dots = []
    for i in range(1, n + 1):
        m = marks.get(i)
        dots.append(f'<span class="vs-dot {m[0]}" title="{m[1]} : {i}e"><b>{i}</b></span>' if m else f'<span class="vs-dot"></span>')
    return ''.join(dots)

TIER = [('Wowhead', '9 déc.', 'A', 'C', 'A'), ('Forever Meta', '12 déc.', 'A', 'B', 'A'),
        ('wowforevertierlist, raid', '8 déc.', 'B', 'C', 'A'), ('wowforevertierlist, donjon', '8 déc.', 'B', 'B', 'B'),
        ('JudgeHype', '25 nov.', 'A', 'B', 'A')]
tier_rows = ''.join(f'<tr><td>{a}<span class="mut sm"> · {d}</span></td><td><span class="vs-t t{x}">{x}</span></td><td><span class="vs-t t{y}">{y}</span></td><td><span class="vs-t t{z}">{z}</span></td></tr>' for a, d, x, y, z in TIER)

SECTION = f'''<section class="band alt" id="versus">
<div class="wrap">
<h2 class="hs"><span class="ico i-spell_frost_frostbolt02" aria-hidden="true"></span><span>Arcanes ou Givre : le verdict du 12 décembre</span></h2>
<p class="vs-dek">Trois jours de logs de raid, plus de 13 000 combats de boss en donjon, les correctifs de décembre et les simulations. <b>Oui, l’Arcanes-Feu est nettement devant</b>, de l’ordre d’un quart à un tiers de dégâts en plus. Le Givre garde deux terrains : Onyxia et le farm en solo.</p>

<div class="vs-face">
  <div class="vs-side a">
    <span class="vs-ic" style="background-image:url({ICO['spell_nature_starfall']})"></span>
    <div><div class="vs-nm">Arcanes-Feu</div><div class="vs-bd">32/16/3 · ta spé 1</div></div>
    <dl><div><dt>Raid</dt><dd>13<sup>e</sup><small>/20</small></dd></div><div><dt>Donjon</dt><dd>4<sup>e</sup><small>/30</small></dd></div><div><dt>Médiane raid</dt><dd>490</dd></div></dl>
  </div>
  <div class="vs-core">
    <div class="vs-big">+29<span>%</span></div>
    <div class="vs-cap">de dégâts en médiane<br>sur les boss de raid</div>
    <div class="vs-vs">VS</div>
  </div>
  <div class="vs-side f">
    <span class="vs-ic" style="background-image:url({ICO['spell_frost_frostbolt02']})"></span>
    <div><div class="vs-nm">Givre</div><div class="vs-bd">18/0/33 · ta spé 2</div></div>
    <dl><div><dt>Raid</dt><dd>20<sup>e</sup><small>/20</small></dd></div><div><dt>Donjon</dt><dd>14<sup>e</sup><small>/30</small></dd></div><div><dt>Médiane raid</dt><dd>381</dd></div></dl>
  </div>
</div>

<div class="vs-cards">
  <div class="vs-card" style="--c:var(--arc)"><div class="k">Raid</div><div class="v">+23 à +29&nbsp;%</div><p>Moyenne et médiane, tous boss. Les meilleurs joueurs : +31&nbsp;%.</p><span class="w">Arcanes</span></div>
  <div class="vs-card" style="--c:var(--arc)"><div class="k">Donjon, boss</div><div class="v">+24 à +40&nbsp;%</div><p>UBRS, Scholomance, Stratholme. LBRS à égalité.</p><span class="w">Arcanes</span></div>
  <div class="vs-card" style="--c:var(--gold)"><div class="k">Onyxia</div><div class="v">égalité</div><p>13 minutes de combat : le mana de l’Arcanes s’épuise, le Givre a une meilleure médiane.</p><span class="w">Au choix</span></div>
  <div class="vs-card" style="--c:var(--frost)"><div class="k">Farm en solo</div><div class="v">Givre</div><p>Survie, contrôle, mana plus simple. Aucun log ne mesure le farm.</p><span class="w">Givre</span></div>
</div>

<div class="vs-grid">
<div class="vs-panel">
  <h3>Raid, boss par boss</h3>
  <p class="sm mut">DPS médian, foreverlogs.gg, 12 déc. vers 12:15 UTC. Les lignes pâles reposent sur moins de 5 parses Givre.</p>
  <div class="vs-key"><span class="a"><i></i>Arcanes</span><span class="f"><i></i>Givre</span></div>
  {duel(RAID, 850, '')}
</div>
<div class="vs-panel">
  <h3>Donjons, les tiens</h3>
  <p class="sm mut">DPS sur les combats de boss (le trash n’est pas enregistré), foreverlogs.gg, 12 déc.</p>
  <div class="vs-key"><span class="a"><i></i>Arcanes</span><span class="f"><i></i>Givre</span></div>
  {duel(DJ, 850, '')}
  <p class="sm mut" style="margin-top:10px">L’écart à ton niveau d’objet (+54&nbsp;%) est sans doute gonflé : le site ne classe un combat « Arcanes » que si Pouvoir des arcanes a été lancé, donc surtout les combats joués en burst.</p>
  <h3 style="margin-top:22px">Classement des 20 spés DPS en raid</h3>
  <div class="vs-rank">{ranks(20, {13: ('a', 'Arcanes'), 19: ('fi', 'Feu'), 20: ('f', 'Givre')})}</div>
  <div class="vs-rk-l"><span>1<sup>re</sup> : Voleur Finesse, 652</span><span>dernière : Givre, 412</span></div>
</div>
</div>

<div class="vs-grid">
<div class="vs-panel">
  <h3>Pourquoi un tel écart</h3>
  <ul class="vs-list">
    <li><b>Correctif du 1<sup>er</sup> déc.</b> : Doigts de givre ne se déclenche plus qu’une fois par vague de Blizzard, moins de Blizzard gratuits, et l’Éclair de givrefeu ne profite plus deux fois des cumuls de Déflagration. Le Givre perd surtout en zone ; ton 32/16/3 ne perd que le double Explosion pyrotechnique.</li>
    <li><b>Aucun réglage du mage depuis</b> : rien le 3, le 4, le 7 ni le 8 décembre, et les réglages du 15 décembre ne concernent que Paladin, Prêtre, Chaman et Guerrier.</li>
    <li><b>Set T1 (Manaflare Regalia), 5 pièces</b> : un bonus par spé. Arcanes : Pouvoir des arcanes revient 60 s plus tôt. Givre : +5&nbsp;% de Doigts de givre. L’avantage va à l’Arcanes.</li>
    <li><b>Gel hivernal</b> n’est plus un affaiblissement de raid : le Givre n’apporte rien au groupe.</li>
    <li><b>Simulations</b> : +14 à +17&nbsp;% pour l’Arcanes sur un boss de 2 min, +45&nbsp;% sur 5 cibles. Une seule simulation de 3 min met le Givre devant de 5&nbsp;% : c’est l’effet mana, le même qu’à Onyxia.</li>
  </ul>
</div>
<div class="vs-panel">
  <h3>Quand le Givre reste le bon choix</h3>
  <ul class="vs-list f">
    <li><b>Farm et quêtes en solo</b> : Bloc de glace, Barrière de glace (renforcée le 11 déc.), Nova de givre et Cône de froid te gardent en vie.</li>
    <li><b>Groupe fragile ou tank qui ne tient pas les packs</b> : l’Explosion des arcanes reprend vite l’aggro, le Givre contrôle.</li>
    <li><b>Onyxia</b>, si ton mana ne tient pas 13 minutes en Arcanes.</li>
    <li><b>JcJ</b>.</li>
  </ul>
  <h3 style="margin-top:20px">Ce que disent les listes</h3>
  <div class="scroll"><table class="vs-tier"><thead><tr><th>Source</th><th><span class="vs-th a">Arcanes</span></th><th><span class="vs-th f">Givre</span></th><th><span class="vs-th fi">Feu</span></th></tr></thead><tbody>{tier_rows}</tbody></table></div>
</div>
</div>

<div class="vs-you">
  <h3>Pour toi, concrètement</h3>
  <ol>
    <li>Reste en <b>Arcanes-Feu 32/16/3 dans tous les donjons de groupe et en raid</b>. Ne change pas de build : tous les mages Arcanes classés jouent ce mélange (31/16/3 affiché dans les logs).</li>
    <li>Passe en <b>Givre 18/0/33 pour le farm, les quêtes et les groupes en difficulté</b>. La double spé est faite pour ça.</li>
    <li><b>À Onyxia</b>, garde l’Arcanes avec tes Gemmes de mana et des potions. Si tu tombes à sec avant la fin, le Givre ne te coûte presque rien.</li>
    <li><b>Le toucher reste ta priorité dans les deux spés</b> (1&nbsp;% ≈ 11,5 de puissance des sorts). Il ne change pas le verdict : il te manque autant de toucher dans un cas que dans l’autre.</li>
    <li>Sur les packs, <b>attends que le tank ait l’aggro</b> avant l’Explosion des arcanes.</li>
  </ol>
</div>

<p class="sm mut vs-foot"><b>Prudence</b> : les raids ont ouvert il y a 2,5 jours et 14 boss sur 22 sont tombés. Le Givre n’a que 61 parses (1 à 4 sur la plupart des boss). Le site compte les dégâts sur toutes les cibles, adds compris, et classe la spé selon les sorts lancés pendant le combat. L’impression d’égalité du 10 décembre venait du premier jour (10 parses Givre). La mise à jour des objets de raid du 14 décembre peut faire bouger les chiffres. Sources : foreverlogs.gg, Forever Meta, wowforevertierlist.com, Wowhead, JudgeHype, notes de correctifs Blizzard, simulations MythicSim, SixtySim et Kovarel.</p>
</div>
</section>
'''

CSS = '''
/* ===== Arcanes ou Givre ===== */
.ico.i-spell_frost_frostbolt02{background-image:url(__FROST__)}
.vs-dek{font-size:18px;max-width:72ch;color:#dcdaf0}
.vs-dek b{color:var(--ink)}
.vs-face{position:relative;display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:stretch;gap:0;margin-top:22px;border-radius:22px;overflow:hidden;border:1px solid var(--line);
  background:linear-gradient(90deg,rgba(180,140,255,.20),rgba(20,22,48,.6) 42%,rgba(20,22,48,.6) 58%,rgba(127,208,255,.16))}
.vs-side{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;gap:14px 16px;padding:22px 24px}
.vs-side.f{grid-template-columns:minmax(0,1fr) auto;text-align:right}
.vs-side.f .vs-ic{order:2}.vs-side.f dl{order:3}
.vs-ic{width:64px;height:64px;border-radius:14px;background:center/cover no-repeat;box-shadow:0 0 0 2px #000,0 0 0 3px var(--sc),0 0 26px -2px var(--sc)}
.vs-side.a{--sc:var(--arc)}.vs-side.f{--sc:var(--frost)}
.vs-nm{font-family:Marcellus,serif;font-size:28px;color:var(--sc);line-height:1.05}
.vs-bd{font-size:14px;color:var(--mut);margin-top:4px}
.vs-side dl{grid-column:1/-1;display:flex;gap:22px;margin:4px 0 0}
.vs-side.f dl{justify-content:flex-end}
.vs-side dl div{min-width:0}
.vs-side dt{font-size:12.5px;color:var(--mut)}
.vs-side dd{margin:0;font-family:Marcellus,serif;font-size:26px}
.vs-side dd sup{font-size:13px}
.vs-side dd small{font-size:14px;color:var(--mut)}
.vs-core{position:relative;display:grid;place-items:center;align-content:center;padding:22px 30px;text-align:center;min-width:210px}
.vs-core::before{content:"";position:absolute;inset:14px;border-radius:50%;background:radial-gradient(closest-side,rgba(233,196,106,.16),transparent);pointer-events:none}
.vs-big{position:relative;font-family:Marcellus,serif;font-size:64px;line-height:1;color:var(--gold);text-shadow:0 0 30px rgba(233,196,106,.35)}
.vs-big span{font-size:30px;margin-left:3px}
.vs-cap{position:relative;font-size:13.5px;color:var(--mut);margin-top:6px;line-height:1.35}
.vs-vs{position:absolute;top:10px;left:50%;transform:translateX(-50%);font-family:Marcellus,serif;font-size:13px;letter-spacing:.2em;color:rgba(233,196,106,.6)}
.vs-cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:14px}
.vs-card{position:relative;padding:16px 16px 44px;border-radius:16px;background:var(--pan);border:1px solid var(--line);overflow:hidden}
.vs-card::before{content:"";position:absolute;inset:0 0 auto 0;height:3px;background:var(--c)}
.vs-card .k{font-size:13px;color:var(--mut)}
.vs-card .v{font-family:Marcellus,serif;font-size:26px;margin-top:4px;color:var(--c);white-space:nowrap}
.vs-card p{font-size:14.5px;margin:8px 0 0;color:#d4d2ea}
.vs-card .w{position:absolute;left:16px;bottom:14px;font-size:12.5px;font-weight:700;padding:2px 10px;border-radius:99px;color:#12132a;background:var(--c)}
.vs-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:14px}
.vs-panel{padding:18px 20px;border-radius:18px;background:var(--pan);border:1px solid var(--line);min-width:0}
.vs-panel h3{font-size:21px}
.vs-panel>p.sm{margin:6px 0 10px}
.vs-key{display:flex;gap:16px;font-size:13.5px;margin-bottom:6px}
.vs-key span{display:inline-flex;align-items:center;gap:7px}
.vs-key i{width:14px;height:6px;border-radius:3px}
.vs-key .a i{background:var(--arc)}.vs-key .f i{background:var(--frost)}
.vs-row{display:grid;grid-template-columns:minmax(7.5em,9.5em) minmax(0,1fr) 4.6em;align-items:center;gap:12px;padding:9px 0;border-top:1px solid rgba(255,255,255,.06)}
.vs-row:first-of-type{border-top:0}
.vs-row.weak{opacity:.55}
.vs-lab b{display:block;font-weight:600;font-size:15px;line-height:1.2}
.vs-lab span{display:block;font-size:12.5px;color:var(--mut);line-height:1.3}
.vs-bars{display:grid;gap:4px}
.vs-b{position:relative;display:flex;align-items:center;gap:8px;height:13px}
.vs-b i{display:block;height:100%;border-radius:0 7px 7px 0}
.vs-b.a i{background:linear-gradient(90deg,rgba(180,140,255,.35),var(--arc))}
.vs-b.f i{background:linear-gradient(90deg,rgba(127,208,255,.3),var(--frost))}
.vs-b span{font-size:12.5px;font-variant-numeric:tabular-nums;color:#cfcbe8}
.vs-gap{font-family:Marcellus,serif;font-size:19px;text-align:right;line-height:1.1;white-space:nowrap}
.vs-gap.a{color:var(--arc)}.vs-gap.f{color:var(--frost)}.vs-gap.e{color:var(--gold)}
.vs-gap small{display:block;font-family:"Source Sans 3",sans-serif;font-size:11px;color:var(--mut);white-space:normal}
.vs-rank{display:grid;grid-template-columns:repeat(20,minmax(0,1fr));gap:4px;margin-top:12px}
.vs-dot{height:26px;border-radius:6px;background:rgba(255,255,255,.06);display:grid;place-items:center;font-size:11.5px}
.vs-dot b{font-weight:700;color:#12132a}
.vs-dot.a{background:var(--arc);box-shadow:0 0 14px rgba(180,140,255,.5)}
.vs-dot.f{background:var(--frost);box-shadow:0 0 14px rgba(127,208,255,.5)}
.vs-dot.fi{background:var(--fire)}
.vs-rk-l{display:flex;justify-content:space-between;font-size:12.5px;color:var(--mut);margin-top:6px}
.vs-list{margin:12px 0 0;padding:0;list-style:none;display:grid;gap:10px}
.vs-list li{position:relative;padding-left:20px;font-size:15.5px}
.vs-list li::before{content:"";position:absolute;left:2px;top:.55em;width:8px;height:8px;transform:rotate(45deg);background:var(--arc);border-radius:2px}
.vs-list.f li::before{background:var(--frost)}
.vs-tier{width:100%;border-collapse:collapse;margin-top:10px;font-size:15px}
.vs-tier th,.vs-tier td{padding:8px 6px;border-top:1px solid rgba(255,255,255,.06);text-align:center}
.vs-tier th:first-child,.vs-tier td:first-child{text-align:left}
.vs-tier thead th{border-top:0;font-weight:600;font-size:13.5px}
.vs-th.a{color:var(--arc)}.vs-th.f{color:var(--frost)}.vs-th.fi{color:var(--fire)}
.vs-t{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:8px;font-family:Marcellus,serif;font-size:17px;color:#12132a}
.vs-t.tA{background:#7be0a0}.vs-t.tB{background:var(--gold)}.vs-t.tC{background:#ff9a7a}.vs-t.tD{background:var(--red)}
.vs-you{margin-top:14px;padding:20px 24px;border-radius:18px;border:1px solid rgba(233,196,106,.35);background:linear-gradient(180deg,rgba(233,196,106,.08),rgba(233,196,106,.02))}
.vs-you h3{color:var(--gold);font-size:22px}
.vs-you ol{margin:12px 0 0;padding-left:22px;display:grid;gap:8px;font-size:16px}
.vs-foot{margin-top:14px;max-width:110ch}
@container (max-width:900px){
  .vs-cards{grid-template-columns:repeat(2,minmax(0,1fr))}
  .vs-grid{grid-template-columns:minmax(0,1fr)}
}
@container (max-width:640px){
  .vs-face{grid-template-columns:minmax(0,1fr);background:linear-gradient(180deg,rgba(180,140,255,.2),rgba(20,22,48,.6) 40%,rgba(20,22,48,.6) 60%,rgba(127,208,255,.16))}
  .vs-side.f{grid-template-columns:auto minmax(0,1fr);text-align:left}
  .vs-side.f .vs-ic{order:0}.vs-side.f dl{order:0}
  .vs-side.f dl{justify-content:flex-start}
  .vs-core{padding:8px 20px 18px}
  .vs-vs{display:none}
  .vs-cards{grid-template-columns:minmax(0,1fr)}
  .vs-row{grid-template-columns:minmax(0,1fr) 4.4em;gap:6px 10px}
  .vs-bars{grid-column:1/-1;grid-row:2}
  .vs-rank{gap:2px}
  .vs-dot{height:22px;font-size:10px}
}
#versus .wrap{container-type:inline-size}
'''.replace('__FROST__', ICO['spell_frost_frostbolt02'])

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80])
    s = s.replace(a, b)

# section + band alternation
rep('<section class="band" id="jeu">', SECTION + '\n<section class="band" id="jeu">')
rep('<section class="band" id="jeu">', '<section class="band alt" id="jeu">')
rep('<section class="band alt" id="videos">', '<section class="band" id="videos">')
rep('<section class="band" id="limites">', '<section class="band alt" id="limites">')
# nav
rep('<div class="ngl">Infos</div><a href="#jeu" data-s="jeu">',
    '<div class="ngl">Infos</div><a href="#versus" data-s="versus"><span class="ico i-spell_frost_frostbolt02" aria-hidden="true"></span>Arcanes ou Givre</a><a href="#jeu" data-s="jeu">')
# pointers
rep('<h2 class="hs"><span class="ico i-inv_misc_note_01" aria-hidden="true"></span><span>Premier jour de logs : l\'Arcanes devant, le Feu derrière</span></h2>',
    '<h2 class="hs"><span class="ico i-inv_misc_note_01" aria-hidden="true"></span><span>Premier jour de logs : l\'Arcanes devant, le Feu derrière</span></h2>\n<p class="vs-up"><b>Mis à jour le 12 décembre</b> : avec trois jours de logs, l’écart s’est creusé (Arcanes +29&nbsp;% sur le Givre en médiane). Les chiffres à jour sont dans <a href="#versus">Arcanes ou Givre</a>.</p>')
i = s.find('</style>'); s = s[:i] + CSS + '.vs-up{margin:10px 0 14px;padding:10px 14px;border-radius:12px;background:rgba(233,196,106,.08);border:1px solid rgba(233,196,106,.3);font-size:15.5px;max-width:80ch}\n' + s[i:]
open(P, 'w').write(s)
print('ok', len(s))
