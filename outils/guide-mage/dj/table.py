import json,sys
sys.path.insert(0,'.')
from score import info
W={'Tête':[16698],'Cou':[20037],'Épaules':[14633],'Dos':[11623],'Torse':[11924],'Poignets':[16703],'Mains':[16705],'Taille':[16702],'Jambes':[14144],'Pieds':[10026],'Doigt':[12543,18103],'Bijou':[270276,260308],'Main droite':[13964],'Main gauche':[18316],'Baguette':[275837]}
cur={k:min(info(str(i))['sc'] for i in v) for k,v in W.items()}
cur['Deux mains']=cur['Main droite']+cur['Main gauche']; cur['À une main']=cur['Main droite']
d=json.load(open('bosses.json'))
out={}
for k,v in d.items():
    for b in v['bosses']:
        for l in b.get('loot',[]):
            i=str(l['item']); f=info(i)
            if not f: print('NOINFO',i); continue
            c=cur.get(f['slot']); dl=None if c is None else round(f['sc']-c,1)
            out[i]=dict(f,delta=dl)
            print(k[:6],b['npc'],(b['fr'] or '')[:18],'|',i,f['n'][:28],f['slot'],f['arm'],'ps',f['ps'],'int',f['int'],'hit',f['hit'],'cr',f['cr'],'sc',f['sc'],'Δ',dl,f['cls'] or '')
json.dump(out,open('loot_info.json','w'),ensure_ascii=False)
print(cur)
