import json, math, re, sys
P = '/home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html'
S = '/tmp/claude-0/s/233639358346/scratchpad/'
s = open(S + 'pd/before.html').read()

ICONS = open(S + 'pd/icons.json').read()
RENDER = open(S + 'pd/render.txt').read()

# ---------- rune circle (static svg) ----------
cx = cy = 200
parts = []
for i in range(72):
    a = i / 72 * 2 * math.pi
    r0 = 178 if i % 6 else 170
    parts.append(f'<line x1="{cx+r0*math.sin(a):.1f}" y1="{cy-r0*math.cos(a):.1f}" x2="{cx+186*math.sin(a):.1f}" y2="{cy-186*math.cos(a):.1f}" stroke-width="{2 if i%6==0 else 1}"/>')
pts = [(cx + 118 * math.sin(i / 7 * 2 * math.pi), cy - 118 * math.cos(i / 7 * 2 * math.pi)) for i in range(7)]
for i in range(7):
    p, q = pts[i], pts[(i + 3) % 7]
    parts.append(f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke-opacity=".55"/>')
for p in pts:
    parts.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="4" fill="#0f1127" stroke-opacity=".9"/>')
RUNE = ('<svg class="pd-rune" viewBox="0 0 400 400" aria-hidden="true"><g fill="none" stroke="#b48cff" stroke-opacity=".5">'
        '<circle cx="200" cy="200" r="192" stroke-opacity=".35"/><circle cx="200" cy="200" r="160" stroke-opacity=".45"/>'
        '<circle cx="200" cy="200" r="118" stroke-dasharray="2 6"/>' + ''.join(parts) + '</g></svg>')

CSS = r'''
/* ===== fiche perso (paper-doll) ===== */
#perso .wrap{container-type:inline-size}
.pd-head{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:18px 28px}
.pd-kick{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:14px;color:var(--mut)}
.pd-kick i{width:4px;height:4px;border-radius:50%;background:var(--gold);opacity:.7}
.pd-kick b{color:var(--gold);font-weight:600}
#perso h1{margin-top:8px;font-size:clamp(40px,6vw,64px);background:linear-gradient(180deg,#fff 30%,#cdbdff);-webkit-background-clip:text;background-clip:text;color:transparent}
.pd-sub{margin:6px 0 0;font-family:Marcellus,serif;font-size:20px;color:var(--arc)}
.pd-specs{display:flex;flex-wrap:wrap;gap:10px}
.pd-spec{min-width:12.5em;padding:10px 14px 12px;border-radius:14px;background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(255,255,255,.012));border:1px solid var(--line)}
.pd-spec .r1{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.pd-spec .lb{font-size:12.5px;color:var(--mut)}
.pd-spec .nm{font-family:Marcellus,serif;font-size:19px;margin-top:1px}
.pd-spec .pt{font-family:Marcellus,serif;font-size:19px;color:var(--gold)}
.pd-spec .tri{display:flex;gap:3px;height:5px;margin-top:9px}
.pd-spec .tri span{border-radius:3px;background:var(--c)}
.pd-spec.a{border-color:rgba(180,140,255,.42);box-shadow:inset 0 0 24px -10px rgba(180,140,255,.5)}
.pd-lede{font-size:17.5px;max-width:70ch;margin:16px 0 0;color:#d9d7ef}
.pd-lede b{color:var(--ink)}

.pd{position:relative;margin-top:24px;display:grid;grid-template-columns:minmax(0,1fr) minmax(240px,290px) minmax(0,1fr);gap:4px 16px;padding:24px 22px 30px;border-radius:22px;
  background:radial-gradient(42% 46% at 50% 36%,rgba(126,86,230,.26),transparent 72%),linear-gradient(180deg,#161a3b,#0f1128 70%);
  border:1px solid rgba(233,196,106,.2);box-shadow:0 40px 80px -40px rgba(0,0,0,.75),inset 0 1px 0 rgba(255,255,255,.05)}
.pd-cn{position:absolute;width:30px;height:30px;border:1.5px solid rgba(233,196,106,.6);pointer-events:none}
.pd-cn.tl{top:9px;left:9px;border-right:0;border-bottom:0;border-top-left-radius:13px}
.pd-cn.tr{top:9px;right:9px;border-left:0;border-bottom:0;border-top-right-radius:13px}
.pd-cn.bl{bottom:9px;left:9px;border-right:0;border-top:0;border-bottom-left-radius:13px}
.pd-cn.br{bottom:9px;right:9px;border-left:0;border-top:0;border-bottom-right-radius:13px}
.pd-col{display:grid;gap:4px;align-content:start}
#perso [data-q="1"]{--qc:#8f8f8f;--qn:#e4e4e4}
#perso [data-q="2"]{--qc:#1eff00;--qn:#62e06c}
#perso [data-q="3"]{--qc:#0070dd;--qn:#62adff}
#perso [data-q="4"]{--qc:#a335ee;--qn:#c27bff}
.pd-it{display:grid;grid-template-columns:46px minmax(0,1fr) auto;align-items:center;gap:12px;width:100%;min-height:60px;padding:6px 10px 6px 6px;border-radius:13px;border:1px solid transparent;background:transparent;color:var(--ink);font:inherit;text-align:left;cursor:pointer;transition:background .15s,border-color .15s}
button.pd-it:hover{background:rgba(255,255,255,.04);border-color:var(--line)}
button.pd-it:focus-visible{outline:2px solid var(--arc);outline-offset:1px}
.pd-it[aria-pressed=true]{background:linear-gradient(90deg,rgba(180,140,255,.14),rgba(180,140,255,.04));border-color:rgba(180,140,255,.45)}
.pd-R .pd-it{grid-template-columns:auto minmax(0,1fr) 46px;text-align:right;padding:6px 6px 6px 10px}
.pd-R .pd-it[aria-pressed=true]{background:linear-gradient(270deg,rgba(180,140,255,.14),rgba(180,140,255,.04))}
.pd-R .pd-it .ic{order:3}.pd-R .pd-it .tx{order:2}.pd-R .pd-it .st{order:1}
.pd-it .ic,.pdd-h .ic{width:46px;height:46px;border-radius:9px;background:#0b0c18 center/cover no-repeat;border:2px solid var(--qc);box-shadow:0 0 0 1px #000,0 0 16px -5px var(--qc),inset 0 0 8px rgba(0,0,0,.7)}
.pd-it .nm{display:block;color:var(--qn);font-weight:600;font-size:15.5px;line-height:1.22}
.pd-it .mt{display:block;font-size:13px;color:var(--mut);margin-top:2px}
.pd-it .mt b{font-weight:600;color:#cfcbe8}
.pd-it .mt em{font-style:normal;color:var(--arc);font-weight:600}
.pd-it .st{width:10px;height:10px;border-radius:50%;background:var(--c);box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 22%,transparent),0 0 12px var(--c)}
.pd-it .st.o{box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 18%,transparent);opacity:.75}
.pd-it.cos{cursor:default;opacity:.5}
.pd-it.cos .ic{border:1.5px dashed #4a4f80;box-shadow:none}
.pd-it.cos .nm{color:var(--mut);font-weight:400}

.pd-mid{display:grid;grid-template-rows:minmax(0,1fr) auto;gap:12px}
.pd-stage{position:relative;min-height:420px;padding-top:58px;display:flex;align-items:flex-end;justify-content:center;overflow:hidden}
.pd-rune{position:absolute;left:50%;top:52%;width:118%;max-width:360px;transform:translate(-50%,-50%);opacity:.6;animation:pdspin 160s linear infinite}
@keyframes pdspin{to{transform:translate(-50%,-50%) rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.pd-rune{animation:none}}
.pd-floor{position:absolute;left:50%;bottom:4px;width:72%;height:26px;transform:translateX(-50%);border-radius:50%;background:radial-gradient(closest-side,rgba(180,140,255,.45),rgba(180,140,255,.08) 60%,transparent)}
.pd-model{position:relative;display:block;height:360px;width:auto;max-width:100%;object-fit:contain;margin-bottom:10px;filter:drop-shadow(0 16px 18px rgba(0,0,0,.65)) drop-shadow(0 0 28px rgba(150,110,255,.28))}
.pd-avg{position:absolute;top:2px;left:50%;transform:translateX(-50%);text-align:center;line-height:1}
.pd-avg small{display:block;font-size:12.5px;color:var(--mut);margin-bottom:4px}
.pd-avg b{font-family:Marcellus,serif;font-weight:400;font-size:34px;color:var(--gold);text-shadow:0 0 18px rgba(233,196,106,.35)}
.pd-weap{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}
.pd-weap .pd-it{grid-template-columns:1fr;justify-items:center;text-align:center;gap:6px;padding:8px 4px;min-height:0}
.pd-weap .pd-it .st{position:absolute;top:4px;left:calc(50% + 20px)}
.pd-weap .pd-it{position:relative}
.pd-weap .pd-it .nm{font-size:13.5px}
.pd-weap .pd-it .mt{font-size:12px}

.pd-bar{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) minmax(0,1.9fr);margin-top:14px;padding-top:16px;border-top:1px solid rgba(233,196,106,.16)}
.pd-stat{padding:0 16px;border-left:1px solid var(--line)}
.pd-stat:first-child{border-left:0;padding-left:6px}
.pd-stat .l{font-size:13px;color:var(--mut)}
.pd-stat .v{font-family:Marcellus,serif;font-size:25px;margin-top:2px;white-space:nowrap}
.pd-stat .v small{font-size:15px;color:var(--mut)}
.pd-hit .r{display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.pd-hit .trk{position:relative;height:8px;margin-top:9px;border-radius:99px;background:rgba(255,255,255,.07);overflow:hidden}
.pd-hit .trk span{position:absolute;inset:0 auto 0 0;border-radius:99px;background:linear-gradient(90deg,#7b5cff,var(--arc));box-shadow:0 0 12px rgba(180,140,255,.6)}
.pd-foot{grid-column:1/-1;display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 20px;margin-top:14px;padding:0 14px;font-size:13px;color:var(--mut)}
.pd-leg{display:flex;flex-wrap:wrap;gap:4px 16px}
.pd-leg span{display:inline-flex;align-items:center;gap:7px}
.pd-leg i{width:8px;height:8px;border-radius:50%;background:var(--c);box-shadow:0 0 8px var(--c)}

.pd-prio{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:18px}
.pd-prio .h{font-family:Marcellus,serif;font-size:17px;margin-right:4px}
.pd-prio button{display:inline-flex;align-items:center;gap:8px;padding:6px 12px 6px 6px;border-radius:99px;border:1px solid var(--line);background:var(--pan);color:var(--ink);font:inherit;font-size:14.5px;cursor:pointer}
.pd-prio button:hover{border-color:rgba(180,140,255,.5);background:var(--pan2)}
.pd-prio button b{display:grid;place-items:center;width:22px;height:22px;border-radius:50%;font-size:12.5px;color:#14122a;background:var(--c)}

.pdd{margin-top:14px;padding:18px 20px;border-radius:18px;background:linear-gradient(180deg,#191d40,#12142e);border:1px solid var(--line);position:relative;overflow:hidden}
.pdd::before{content:"";position:absolute;inset:0 auto 0 0;width:3px;background:var(--c)}
.pdd-h{display:flex;flex-wrap:wrap;align-items:center;gap:12px 14px}
.pdd-h .t{flex:1 1 14em;min-width:0}
.pdd-h .mt{font-size:13px;color:var(--mut)}
.pdd-h h3{font-size:24px;color:var(--qn,var(--ink));margin-top:2px}
.pdd-h .verd{flex:none}
.pdd-path{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1fr);align-items:stretch;gap:8px;margin-top:16px}
.pdd-step{padding:10px 12px;border-radius:12px;background:rgba(255,255,255,.035);border:1px solid var(--line)}
.pdd-step .l{font-size:12.5px;color:var(--mut)}
.pdd-step .v{font-size:15.5px;margin-top:3px}
.pdd-step.g{border-color:rgba(233,196,106,.35);background:rgba(233,196,106,.06)}
.pdd-step.g .l{color:var(--gold)}
.pdd-ar{align-self:center;color:var(--gold);font-size:22px;line-height:1;opacity:.8}
.pdd-x{margin:14px 0 0;font-size:16px;color:#dcdaf0;max-width:80ch}

@container (max-width:900px){
  .pd{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .pd-mid{grid-column:1/-1;order:-1;max-width:420px;width:100%;margin:0 auto 10px}
  .pd-stage{min-height:370px}
  .pd-model{height:300px}
  .pd-bar{grid-template-columns:repeat(4,minmax(0,1fr))}
  .pd-hit{grid-column:1/-1;border-left:0;padding:14px 6px 0;margin-top:14px;border-top:1px solid var(--line)}
}
@container (max-width:600px){
  .pd{grid-template-columns:minmax(0,1fr);padding:18px 12px 14px}
  .pd-R .pd-it{grid-template-columns:46px minmax(0,1fr) auto;text-align:left;padding:6px 10px 6px 6px}
  .pd-R .pd-it .ic{order:0}.pd-R .pd-it .tx{order:0}.pd-R .pd-it .st{order:0}
  .pd-R .pd-it[aria-pressed=true]{background:linear-gradient(90deg,rgba(180,140,255,.14),rgba(180,140,255,.04))}
  .pd-bar{grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 0}
  .pd-stat:nth-child(odd){border-left:0;padding-left:6px}
  .pd-stage{min-height:330px}
  .pd-model{height:260px}
  .pdd-path{grid-template-columns:minmax(0,1fr)}
  .pdd-ar{transform:rotate(90deg);justify-self:center}
}
'''

HEADER = '''<header class="band top" id="perso">
<div class="wrap">
<div class="pd-head">
  <div>
    <div class="pd-kick"><b>Humain</b><i></i>Mage niveau 60<i></i>&lt;Under Average&gt;<i></i>EU, règles Normal</div>
    <h1>Tim Jedusor</h1>
    <p class="pd-sub">Mage Arcanes-Feu en pré-raid</p>
  </div>
  <div class="pd-specs">
    <div class="pd-spec a"><div class="r1"><span class="lb">Spé 1 · raid et donjons</span><span class="pt">32/16/3</span></div><div class="nm">Arcanes-Feu</div><div class="tri"><span style="flex:32;--c:var(--arc)"></span><span style="flex:16;--c:var(--fire)"></span><span style="flex:3;--c:var(--frost)"></span></div></div>
    <div class="pd-spec"><div class="r1"><span class="lb">Spé 2 · farm et quêtes</span><span class="pt">18/0/33</span></div><div class="nm">Givre</div><div class="tri"><span style="flex:18;--c:var(--arc)"></span><span style="flex:33;--c:var(--frost)"></span></div></div>
  </div>
</div>
<p class="pd-lede">Ton équipement est pré-raid, ilvl moyen <b id="avg2">57,4</b>. <b>Priorités</b> : un vrai bijou à la place du Fermoir de la poste d’Hyjal, des bottes (ilvl 46), puis le toucher vers 17 %. Clique un objet pour voir quoi viser, survole-le pour sa fiche.</p>

<div class="pd" id="doll">
  <i class="pd-cn tl"></i><i class="pd-cn tr"></i><i class="pd-cn bl"></i><i class="pd-cn br"></i>
  <div class="pd-col pd-L" id="cL"></div>
  <div class="pd-mid">
    <div class="pd-stage">
      __RUNE__
      <div class="pd-floor"></div>
      <img class="pd-model" src="__RENDER__" alt="Tim Jedusor en jeu : robe rouge et blanche, épaulières dorées, dague et livre en main" width="314" height="604">
      <div class="pd-avg"><small>ilvl moyen</small><b id="avg">57,4</b></div>
    </div>
    <div class="pd-weap" id="cW"></div>
  </div>
  <div class="pd-col pd-R" id="cR"></div>
  <div class="pd-bar">
    <div class="pd-stat"><div class="l">Puissance des sorts</div><div class="v">≈ 261</div></div>
    <div class="pd-stat"><div class="l">Intelligence</div><div class="v">≈ 248</div></div>
    <div class="pd-stat"><div class="l">Critique</div><div class="v">≈ 7 <small>%</small></div></div>
    <div class="pd-stat"><div class="l">Mana</div><div class="v">≈ 4 650</div></div>
    <div class="pd-stat pd-hit"><div class="r"><span class="l">Toucher des sorts</span><span class="l">cap ≈ 17 %</span></div><div class="v">≈ 7,0 <small>% · il manque ≈ 10 points</small></div><div class="trk" role="img" aria-label="environ 7 % de toucher sur 17 %"><span style="width:41%"></span></div></div>
  </div>
  <div class="pd-foot">
    <span>Armurerie Blizzard du 12/12, 01:33 UTC, recalculée pour ta tenue Arcanes-Feu (Mantelet nécropile au lieu des Espauliers), hors talents.</span>
    <span class="pd-leg"><span style="--c:var(--red)"><i></i>À changer en priorité</span><span style="--c:var(--amb)"><i></i>À améliorer</span><span style="--c:var(--grn)"><i></i>Bon pour l’instant</span></span>
  </div>
</div>

<div class="pd-prio" id="prio"><span class="h">Ordre des priorités</span></div>
<div class="pdd" id="det" aria-live="polite"></div>
<script type="application/json" id="pdicons">__ICONS__</script>
</div>
</header>'''
HEADER = HEADER.replace('__RUNE__', RUNE).replace('__RENDER__', RENDER).replace('__ICONS__', ICONS)

JS = r'''const C={p:'var(--red)',m:'var(--amb)',o:'var(--grn)'};
const VL={p:'À changer en priorité',m:'À améliorer',o:'Bon pour l’instant'};
const IC=JSON.parse(document.getElementById('pdicons').textContent);
const slots=[
{k:'head',c:'L',n:'Tête',cur:'Masque de Brume-funeste',i:62,q:3,v:'m',s:1,t:'Turban de tisse-sort (Général Drakkisath, UBRS) : +33 PS et 1 % de toucher',b:'Sorcerer’s Crown (T0.5)',x:'Bonne prise (+23 Int, +14 PS). C’est ta 4e pièce Brume-funeste : tu peux remplacer une autre pièce du set sans perdre le bonus 3 pièces (+18 PS). Garde l’Arcanum de focalisation pour le casque que tu porteras en raid.'},
{k:'neck',c:'L',n:'Cou',cur:'Pendentif de cristal arcanique',i:52,q:3,v:'o',t:'Collier de coquillages nacrés (Maître canonnier Willey, Stratholme)',b:'Collier de coquillages nacrés',x:'Faible priorité. Pas d’enchantement avant le collier définitif.'},
{k:'sh',c:'L',n:'Épaules',cur:'Mantelet nécropile',i:61,q:3,v:'m',t:'Thuzadin Mantle (Rivendare), Soulstealer Mantle (Ramstein) ou Châle funéraire (monstres de Scholomance)',b:'Sorcerer’s Mantle (T0.5)',x:'+9 PS et +11 Int en Arcanes-Feu. En Givre, garde les Espauliers célestes (+27 dégâts de Givre) : c’est ce que l’armurerie te montre en ce moment, et c’est le bon choix pour cette spé. Une 2e pièce nécropile (bottes, Scholomance) donnerait +0,5 % de toucher.'},
{k:'back',c:'L',n:'Dos',cur:'Cape de l’esprit follet',i:52,q:3,v:'m',r:1,t:'Cape en tisse-arcane (75 Réals, Pix Xizzix)',b:'Cape en tisse-arcane',x:'Elle apporte 1 % de toucher. Deuxième achat de Réals.'},
{k:'chest',c:'L',n:'Torse',cur:'Robe de la couronne royale',i:60,q:3,v:'o',t:'Robe de magistère (Drakkisath) ou Robes of Dark Summons (Impaan, Blackmaw Hold)',b:'Robe de l’archimage (couture, liée quand ramassée)',x:'Pas d’enchantement tant que tu vises la Robe de magistère : il partirait avec la robe actuelle.'},
{k:'shirt',c:'L',n:'Chemise',cur:'Chemise rouge en lin',q:1,cos:1},
{k:'tabard',c:'L',n:'Tabard',cur:'Tabard',cos:1,empty:1},
{k:'wr',c:'L',n:'Poignets',cur:'Brassards de Brume-funeste',i:57,q:3,v:'m',s:1,t:'Manchettes de magistère (BoE, BRS) ou Bracelets de prisonnier (quête « Le philtre d’amour », BRD)',b:'Sorcerer’s Bindings (T0.5)',x:'N’enchante pas ces poignets : ils partent bientôt. Change-les en même temps que la taille.'},
{k:'hands',c:'R',n:'Mains',cur:'Protège-mains de Brume-funeste',i:59,q:3,v:'m',s:1,t:'Mains de puissance (Intendant Zigris, LBRS)',b:'Sorcerer’s Gauntlets (T0.5)',x:'Ces mains portent du toucher : garde-les, et remplace plutôt les poignets ou la taille.'},
{k:'waist',c:'R',n:'Taille',cur:'Ceinture de Brume-funeste',i:58,q:3,v:'m',s:1,r:1,t:'Corde de magicien (100 Réals) ou Écharpe de Ban’thok (Ok’thor, arène de BRD)',b:'Ceinture de l’archimage (≈ 550-625 po)',x:'Avec le masque, tu as 4 pièces Brume-funeste : remplace la taille ou les poignets sans perdre le bonus 3 pièces (+18 PS).'},
{k:'legs',c:'R',n:'Jambes',cur:'Pantalon en tisse-fantôme',i:58,q:2,v:'m',t:'Pantalon du voile céleste (Omokk, LBRS) ou Jambières de magistère (Baron Rivendare, Stratholme)',b:'Sorcerer’s Leggings (T0.5)',x:'Ajoute l’Arcanum de focalisation sur le pantalon que tu garderas.'},
{k:'feet',c:'R',n:'Pieds',cur:'Bottes noires en tisse-mage',i:46,q:2,v:'p',t:'Bottes de précision de Kayser (Maître de guerre Voone, LBRS), ou Bottes nécropiles (Scholomance) pour le bonus 2 pièces',b:'Sorcerer’s Sandals (T0.5)',x:'Ton plus petit niveau d’objet (46), de loin. Premier drop à viser.'},
{k:'r1',c:'R',n:'Bague 1',cur:'Pierre chantante de Forgefer',i:60,q:3,v:'o',t:'—',b:'Pierre chantante de Forgefer',x:'Déjà BiS Arcanes : ne touche à rien.'},
{k:'r2',c:'R',n:'Bague 2',cur:'Anneau de rumination',i:63,q:3,v:'m',r:1,t:'Anneau de canaliste (75 Réals, Pix Xizzix)',b:'Anneau de canaliste',x:'Bon butin de Rend (UBRS) : +1 % de critique et 5 mana toutes les 5 s, à la place d’un ilvl 44. L’Anneau de canaliste reste meilleur (+14 Int, +9 PS, +1 % de toucher) : c’est toujours ton premier achat de Réals. Tu viens de mettre l’Anneau de catalyste : l’armurerie ne le montre pas encore, envoie-moi ses stats pour trancher.'},
{k:'t1',c:'R',n:'Bijou 1',cur:'Icône vilebranche purifiée',i:51,q:2,v:'m',t:'Œil de la Bête (quête « La reddition du général Drakkisath », UBRS)',b:'Emblème draconique imprégné (Drakkisath)',x:'Passif acceptable en attendant (+0,5 % de critique, +8 PS). Emblème contre Onyxia, Highborne Research Tablet contre nagas et satyres.'},
{k:'t2',c:'R',n:'Bijou 2',cur:'Fermoir de la poste d’Hyjal',i:58,q:2,v:'p',r:1,t:'Œil de la Bête (UBRS), puis Analyseur de faiblesse (125 Réals)',b:'Œil de la Bête',x:'+10 de résistance Givre et Nature et +5 % de vitesse de course : aucun dégât. Pratique pour voyager, mais n’importe quel bijou avec de la puissance des sorts ou du critique fait mieux en donjon.'},
{k:'mh',c:'W',n:'Main droite',cur:'Dague sorcière',i:62,q:3,v:'o',t:'C’est déjà ta cible sans achat',b:'Lame feuille-de-saule (BoE ≈ 600-680 po)',x:'+72 PS, +8 Int, 4 de pénétration. L’armurerie ne montre aucun enchantement sur la dague : pose Révélation dessus.'},
{k:'oh',c:'W',n:'Main gauche',cur:'Colifichet en obsidienne',i:58,q:3,v:'o',t:'Tome des Égarés (Drakkisath)',b:'Therazane’s Touch (Garde Foudrepique exalté)',x:'Enchante seulement la main gauche que tu gardes.'},
{k:'rg',c:'W',n:'Baguette',cur:'Allumette de Gangrechique',i:58,q:2,v:'o',t:'Stylet d’os (Sombremaître Gandling, Scholomance)',b:'Stylet d’os',x:'Faible priorité.'}
];
const WI={"head":16698,"neck":20037,"sh":14633,"back":11623,"chest":11924,"wr":16703,"hands":16705,"waist":16702,"legs":14144,"feet":10026,"r1":12543,"r2":18103,"t1":270276,"t2":260308,"mh":13964,"oh":18316,"rg":275837};
const tile=s=>{
  if(s.cos)return `<div class="pd-it cos"${s.q?` data-q="${s.q}"`:''}><span class="ic"${IC[s.k]?` style="background-image:url(${IC[s.k]})"`:''}></span><span class="tx"><span class="nm">${s.empty?'Tabard':s.cur}</span><span class="mt">${s.empty?'vide':s.n+' · cosmétique'}</span></span><span></span></div>`;
  return `<button class="pd-it" type="button" data-k="${s.k}" data-tt="${WI[s.k]}" data-q="${s.q}" aria-pressed="false" style="--c:${C[s.v]}"><span class="ic" style="background-image:url(${IC[s.k]})"></span><span class="tx"><span class="nm">${s.cur}</span><span class="mt">${s.n}${s.c==='W'?'<br>':' · '}niv. <b>${s.i}</b>${s.s?' · <em>Set</em>':''}${s.r?' · <em>Réals</em>':''}</span></span><span class="st ${s.v==='o'?'o':''}" title="${VL[s.v]}"></span></button>`};
const put=(id,c)=>{document.getElementById(id).innerHTML=slots.filter(s=>s.c===c).map(tile).join('')};
put('cL','L');put('cR','R');put('cW','W');
const gear=slots.filter(s=>!s.cos);
const avg=(gear.reduce((a,s)=>a+s.i,0)/gear.length).toFixed(1).replace('.',',');
document.getElementById('avg').textContent=avg;document.getElementById('avg2').textContent=avg;
const det=document.getElementById('det');
const show=k=>{const s=slots.find(x=>x.k===k);
document.querySelectorAll('.pd-it[data-k]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));
det.style.setProperty('--c',C[s.v]);
det.innerHTML=`<div class="pdd-h" data-q="${s.q}"><span class="ic" data-tt="${WI[s.k]}" style="background-image:url(${IC[s.k]})"></span><div class="t"><div class="mt">${s.n} · niv. ${s.i}</div><h3>${s.cur}</h3></div><span class="verd" style="--c:${C[s.v]}">${VL[s.v]}</span></div>
<div class="pdd-path"><div class="pdd-step"><div class="l">Porté</div><div class="v">${s.cur}</div></div><span class="pdd-ar" aria-hidden="true">›</span><div class="pdd-step"><div class="l">Prochaine cible, sans achat</div><div class="v">${s.t}</div></div><span class="pdd-ar" aria-hidden="true">›</span><div class="pdd-step g"><div class="l">Pré-BiS Arcanes</div><div class="v">${s.b}</div></div></div>
<p class="pdd-x">${s.x}</p>`};
document.getElementById('doll').addEventListener('click',e=>{const b=e.target.closest('.pd-it[data-k]');if(b)show(b.dataset.k)});
const PR=[['t2','p','Bijou 2 : un bijou offensif'],['feet','p','Pieds : des bottes (46)'],['mh','m','Révélation sur la dague'],['r2','m','Bague 2 : Anneau de canaliste']];
document.getElementById('prio').insertAdjacentHTML('beforeend',PR.map(([k,v,t],i)=>`<button type="button" data-k="${k}" style="--c:${C[v]}"><b>${i+1}</b>${t}</button>`).join(''));
document.getElementById('prio').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;show(b.dataset.k);const el=document.querySelector(`.pd-it[data-k="${b.dataset.k}"]`);el&&el.focus({preventScroll:true});det.scrollIntoView({behavior:'smooth',block:'nearest'})});
show('t2');
'''

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

# header
a = s.find('<header class="band top" id="perso">'); b = s.find('</header>', a) + 9
s = s[:a] + HEADER + s[b:]
# js: from const C= through the sig animation line
a = s.find("const C={p:'var(--red)'"); b = s.find("p.style.strokeDashoffset='0')));", a); b = s.find('\n', b) + 1
assert a > 0 and b > a
s = s[:a] + JS + s[b:]
# css: append to first </style>
i = s.find('</style>'); s = s[:i] + CSS + s[i:]

# ---- data/text updates across the page ----
rep("Reste à faire : reposer l’enchantement Révélation sur la dague, retirer le Talisman de gardien et taper <code>/combatlog</code>.",
    "Reste à faire : poser l’enchantement Révélation sur la dague (l’armurerie n’en montre aucun) et taper <code>/combatlog</code>. Ton Fermoir de la poste d’Hyjal ne fait aucun dégât : remplace-le dès que tu as un bijou offensif.")
rep("['0-3','Retirer le Talisman de gardien pour n’importe quel bijou offensif']", "['0-3','Remplacer le Fermoir de la poste d’Hyjal par n’importe quel bijou offensif']")
rep("'Quête « General Drakkisath’s Demise », UBRS','Talisman de gardien (50)',1]", "'Quête « General Drakkisath’s Demise », UBRS','Fermoir de la poste d’Hyjal (58)',1]")
rep("['272406','Bague','75 Réals','Anneau purifié (44)',1]", "['272406','Bague','75 Réals','Anneau de rumination (63)',1]")
rep("['Anneau de canaliste',75,'remplace l’Anneau purifié (44)']", "['Anneau de canaliste',75,'+1 % de toucher, mieux que l’Anneau de rumination']")
rep("['Bague 2','Anneau purifié',44,", "['Bague 2','Anneau de rumination',63,")
rep("['Bijou 2','Talisman de gardien',50,", "['Bijou 2','Fermoir de la poste d’Hyjal',58,")
rep("['Pieds','Bottes en tisse-mage noir',46,", "['Pieds','Bottes noires en tisse-mage',46,")
rep("['Bague 1','Pierre chantante d’Ironforge',60,", "['Bague 1','Pierre chantante de Forgefer',60,")
rep("270081, 270276, 1490,", "18103, 270276, 260308,")
rep('<b>55,8</b><small>ilvl moyen', '<b>57,4</b><small>ilvl moyen')

# tooltips
tt = open(S + 'tt/tt.json').read().replace('</', '<\\/')
a = s.find('<script type="application/json" id="ttdata">') + len('<script type="application/json" id="ttdata">'); b = s.find('</script>', a); s = s[:a] + tt + s[b:]
open(P, 'w').write(s)
print('ok', len(s))
