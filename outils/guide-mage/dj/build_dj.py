import json,base64,os,re,sys,html
sys.path.insert(0,'.')
from score import info
B=json.load(open('bosses.json'))
L=json.load(open('loot_info.json'))
page=open('/home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html').read()
IT=json.loads(re.search(r'id="idata">(.*?)</script>',page,re.S).group(1))
PLAN=set(IT)|{'22339','16688'}
QUEST={'12780':'Quête « Œil de la Bête »','12335':'Gemme du Sceau de l’Ascension','12336':'Gemme du Sceau de l’Ascension','12337':'Gemme du Sceau de l’Ascension'}
KEYS={'18249':'Clé en croissant : ouvre Hache-Tripes Nord et Ouest','12382':'Clé de la ville : raccourci côté mort-vivant','18268':'Clé de la porte intérieure (Nord)'}
OWN={'16698','13964','18316','11924','11623'}
FAM={10299:'h',9219:'og',9218:'og',9217:'og',9196:'og',9236:'tr',9237:'tr',16080:'ta',10596:'sp',10376:'sp',10584:'og',9718:'og',9596:'or',10263:'fg',9736:'or',10220:'wo',10268:'wo',9568:'dr',
9816:'fi',10264:'dr',10899:'or',10509:'or',10429:'or',10339:'dr',10430:'cl',16042:'dr',10363:'dr',
14861:'un',10506:'ba',10503:'hw',11622:'sk',10433:'sc',10432:'sc',14516:'sc',10508:'un',16118:'sk',10505:'un',11261:'sc',10901:'ab',10507:'ab',10504:'un',10502:'un',1853:'h',
10393:'sk',11058:'un',10558:'gh',10516:'gh',11143:'sk',10808:'ab',11032:'h',11120:'h',10997:'h',10811:'h',10812:'dl',16101:'gh',
10435:'h',10809:'ba',10437:'ne',10436:'gh',10438:'un',10439:'ab',11121:'sc',10440:'sc',
14354:'im',14327:'el',14349:'im',13280:'wa',11490:'sa',11491:'tf',11492:'sa',16097:'el',
11489:'tf',11487:'el',11488:'el',11467:'el',11496:'dl',11486:'el',14506:'dl',
14326:'og',14322:'og',14321:'og',14323:'og',14325:'og',14324:'og',11501:'og',14353:'gn',
247206:'fg',247412:'im',247195:'be',247198:'be',247231:'gh',247209:'hy',247207:'be',247234:'sa',
261974:'fi',262297:'wa',261811:'un?',272561:'ea',262127:'rh',261812:'cr',261813:'ra',262081:'li',261809:'ti',261784:'rh',261993:'go'}
FAMN={'Matriarche tissetunnel':'sp','Vagabond frôlelune':'ow','Sabella Sans-Regard':'un?','Gortek l\'apprenti':'hy','Titanosaure':'de'}
FI={'h':'inv_misc_head_human_01','hw':'inv_misc_head_human_02','og':'ability_warrior_rampage','tr':'inv_misc_head_troll_01','ta':'inv_misc_head_tauren_01','sp':'ability_hunter_pet_spider','or':'inv_misc_head_orc_01','fg':'spell_shadow_summonfelguard','wo':'ability_hunter_pet_wolf','dr':'inv_misc_head_dragon_black','fi':'spell_fire_elemental_totem','cl':'inv_misc_monsterclaw_04','un':'inv_misc_head_undead_01','ba':'ability_hunter_pet_bat','sk':'spell_shadow_raisedead','sc':'inv_misc_head_scourge_01','ab':'spell_shadow_deathcoil','gh':'spell_shadow_animatedead','dl':'ability_mount_dreadsteed','ne':'inv_misc_ahnqirajtrinket_01','im':'spell_shadow_summonimp','el':'inv_misc_head_elf_02','wa':'spell_frost_summonwaterelemental','sa':'spell_shadow_summonsuccubus','tf':'spell_nature_forceofnature','gn':'inv_misc_head_gnome_01','be':'ability_hunter_pet_bear','hy':'ability_hunter_pet_hyena','ea':'spell_nature_earthelemental_totem','rh':'ability_hunter_pet_rhino','cr':'ability_hunter_pet_crocolisk','ra':'ability_hunter_pet_raptor','li':'spell_nature_lightningshield','ti':'achievement_dungeon_ulduarraid_misc_01','go':'ability_hunter_pet_gorilla','ow':'ability_hunter_pet_owl','de':'ability_hunter_pet_devilsaur','un?':'spell_shadow_soulgem'}
# manual: npc -> (cat, note)
OV={10299:('u','Donne la quête du Sceau de l’Ascension (UBRS) : approche-toi, il se transforme.'),
10220:('s','Sur le chemin de Wyrmthalak.'),10268:('s','Arrive après Halycon, sur le chemin de Wyrmthalak.'),
10376:('u','Rare : épaules à prendre s’il est là.'),
9816:('u','Passage obligé : sa mort ouvre la suite d’UBRS.'),10509:('u','Rare : tiare des Arcanes et bijou si tu le croises.'),
10430:('s','Sur le chemin de Drakkisath.'),16042:('k','Seulement avec le Brasero d’appel (chaîne T0.5).'),
10506:('u','Optionnel : il faut le Sang des innocents (quête).'),10432:('u','Bague à 4 % : bonus si elle tombe.'),
10505:('u','Passage obligé : une des 6 salles qui font venir Gandling.'),11261:('u','Passage obligé : une des 6 salles.'),10901:('u','Passage obligé : une des 6 salles.'),10507:('u','Passage obligé : une des 6 salles.'),10504:('u','Passage obligé : une des 6 salles.'),10502:('u','Passage obligé : une des 6 salles.'),
10437:('u','Passage obligé : une des 3 ziggourats.'),10436:('u','Passage obligé : une des 3 ziggourats.'),10438:('u','Passage obligé : une des 3 ziggourats.'),
10435:('k',None),11143:('u','Optionnel : 3 boîtes aux lettres. Petit bonus de set.'),
10808:('s','Sur le chemin du Bastion.'),11032:('s','Sur le chemin de Dathrohan.'),10811:('s','Sur le chemin de Dathrohan.'),
14354:('u','La Clé en croissant ouvre Nord et Ouest. Le Colifichet est déjà à toi.'),11491:('s','Ouvre la porte vers Alzzin.'),
11496:('k','Désactive d’abord les 5 pylônes.'),
14326:('s','À épargner pour le tribut.'),14322:('s','À épargner pour le tribut.'),14321:('s','À épargner pour le tribut.'),14323:('s','À contourner pour le tribut.'),14325:('s','À contourner pour le tribut.'),14353:('s','Coffre du tribut : rien de mieux pour toi.'),
14506:('s','Invocation de la quête démoniste : épaulière de Feu seulement.'),247231:('u','Petit gain sur la tête.'),261813:('u','Bague de toucher, petit gain.'),11058:('s','Nouveau boss de Forever : veste à peine meilleure que ta robe.')}
ORDER=['lbrs','ubrs','blackmaw','scholomance','strat_undead','strat_live','dm_west','dm_east','dm_north','shapers_terrace']
SHORT={'lbrs':'LBRS','ubrs':'UBRS','blackmaw':'Noiregueules','scholomance':'Scholomance','strat_undead':'Strat · morts','strat_live':'Strat · vivants','dm_west':'Hache-Tripes O','dm_east':'Hache-Tripes E','dm_north':'Hache-Tripes N','shapers_terrace':'Terrasse'}
TAG={'lbrs':'Ce soir : bottes, gants, jambes, bijou et les Ordres de Drakkisath.','ubrs':'Turban, Emblème et Œil de la Bête : le gros des améliorations.','blackmaw':'La Robe des invocations sombres : +1,8 % de toucher, 32 % de chance.','scholomance':'Épaules, robe d’Alanna et baguette. Dague et masque déjà pris.','strat_undead':'Deux épaules au-dessus du lot et le chapeau de Barthilas.','strat_live':'Collier de Willey et linceul de Dathrohan.','dm_west':'Une robe chez Immol’thar, le reste ne sert pas.','dm_east':'La Clé en croissant et une bague de toucher.','dm_north':'Rien pour un mage : seulement des Réals.','shapers_terrace':'Rien d’important pour toi pour l’instant.'}
def b64(p): return 'data:image/jpeg;base64,'+base64.b64encode(open(p,'rb').read()).decode()
icons={}
def ic(n,big=False):
    k=('f:' if big else '')+n
    if k not in icons:
        p=f'fam/{n}.jpg' if big else f'ic36/{n}.jpg'
        if not os.path.exists(p): return ''
        icons[k]=b64(p)
    return k
D=[]
for dk in ORDER:
    v=B[dk]; bosses=[]; n=0
    for b in v['bosses']:
        npc=b.get('npc'); n+=1
        loot=[]
        for l in b.get('loot',[]):
            i=str(l['item']); f=L.get(i)
            if not f: continue
            tag=None
            if i in QUEST: tag=('q',QUEST[i])
            elif i in KEYS: tag=('key',KEYS[i])
            elif i in OWN: tag=('own','Déjà à toi')
            elif i in PLAN: tag=('plan','Dans ton parcours')
            dl=f.get('delta')
            if not tag and (dl is None or dl<3): continue
            ch=l.get('chance'); ch=None if ch in (None,'') else float(ch)
            loot.append(dict(i=i,n=f['n'],sl=f['slot'] or '',ic=ic(f['ic']) if f.get('ic') else '',q=f['q'],ch=ch,dl=dl,tag=tag))
        rare=(not b.get('real')) and b.get('optional')
        # auto category
        best=max([x['dl'] or 0 for x in loot]+[0])
        cat='s'
        if any(x['tag'] and x['tag'][0] in('plan','q') for x in loot): cat='k'
        elif not rare and any((x['dl'] or 0)>=8 and (x['ch'] or 99)>=6 for x in loot): cat='k'
        elif loot: cat='u'
        note=None
        if npc in OV:
            c,nt=OV[npc]; cat=c; note=nt
        fam=FAM.get(npc) or FAMN.get(b['fr'],'un?')
        last=b is [x for x in v['bosses'] if x.get('real')][-1] if b.get('real') else False
        bosses.append(dict(n=n,npc=npc,fr=b['fr'],en=b['en'],w=b.get('wing') or '',real=bool(b.get('real')),opt=bool(b.get('optional')),rare=bool(rare),acc=b.get('access') or '',cat=cat,note=note,fam=ic(FI[fam],True),loot=sorted(loot,key=lambda x:(x['tag'] is None or x['tag'][0]!='plan',-(x['dl'] or 0))),last=last))
    # mark last real boss = final
    reals=[x for x in bosses if x['real']]
    for x in bosses: x['last']=False
    fin={'lbrs':9568,'ubrs':10363,'scholomance':1853,'strat_live':10812,'strat_undead':10440,'dm_east':11492,'dm_west':11486,'dm_north':11501,'blackmaw':247234,'shapers_terrace':261809}[dk]
    for x in bosses:
        if x['npc']==fin: x['last']=True
    rl=sum(3 if x['last'] else 1 for x in reals)
    D.append(dict(k=dk,n=v['name_fr'],en=v.get('name_en',''),s=SHORT[dk],lv=v.get('level',''),lay=v.get('layout',''),tag=TAG[dk],reals=rl,b=bosses))
json.dump(D,open('djdata.json','w'),ensure_ascii=False)
json.dump(icons,open('djicons.json','w'))
for d in D:
    print(d['k'],d['reals'],[ (x['n'],x['cat']) for x in d['b']])
print(len(icons),sum(map(len,icons.values())))
