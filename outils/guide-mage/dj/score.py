import json,re,os,html
def load(i):
    for p in (f'raw_it/{i}.json',f'../tt/raw/{i}.json'):
        if os.path.exists(p): return json.load(open(p))
def info(i):
    d=load(i)
    if not d or not d.get('tooltip'): return None
    t=re.sub(r'<!--.*?-->','',d['tooltip']); x=html.unescape(re.sub(r'<[^>]+>',' ',t)); x=re.sub(r'\s+',' ',x); x=re.split(r' \(\d/\d\)| \(2\) Set',x)[0]
    ps=sum(int(m) for m in re.findall(r'(?:dégâts et les soins|dégâts et soins)[^.]*?de (\d+) au maximum',x))
    ps+=sum(int(m) for m in re.findall(r'dégâts infligés (?:par les sorts|et les soins prodigués par les sorts)[^.]*?de (\d+)',x))
    ps+=sum(int(m) for m in re.findall(r'dégâts des sorts et effets magiques d.un maximum de (\d+)',x))
    fire=sum(int(m) for m in re.findall(r'magiques de feu d.un maximum de (\d+)',x))
    arc=sum(int(m) for m in re.findall(r'magiques des arcanes d.un maximum de (\d+)',x))
    it=sum(int(m) for m in re.findall(r'\+(\d+) Intelligence',x))
    hit=sum(float(m) for m in re.findall(r'augmente vos chances de toucher de (\d+(?:\.\d+)?) ?%',x))
    cr=sum(float(m) for m in re.findall(r'coup critique[^.]*?de (\d+(?:\.\d+)?) ?%',x))
    pen=sum(int(m) for m in re.findall(r'pénètrent (\d+)',x))
    m=re.search(r"Niveau d'objet (\d+)",x); il=int(m.group(1)) if m else 0
    slot=None
    k=x.find('Lié quand'); y=x[k:k+140] if k>=0 else x[:200]
    m=re.search(r'(Tête|Cou|Épaules|Epaule|Dos|Torse|Poignets|Mains|Taille|Jambes|Pieds|Doigt|Bijou|Main droite|Tenu\(e\) en main gauche|Main gauche|Deux mains|À une main|À distance|Baguette|Arme d.hast)',y)
    if m: slot={'Epaule':'Épaules','Tenu(e) en main gauche':'Main gauche','À distance':'Baguette'}.get(m.group(1),m.group(1))
    arm=next((a for a in ['Tissu','Cuir','Mailles','Plaques','Bâton','Dague','Épée','Masse','Baguette','Hache'] if re.search(r'\b'+a+r'\b',x[:300])),None)
    cls=re.search(r'Classes ?: ([^.]*?)(?: Niveau|$)',x)
    q=d.get('quality')
    sc=ps+0.9*arc+0.45*fire+0.45*it+13*min(hit,10)+9*cr+0.5*pen
    return dict(id=i,n=d['name'].strip('[]'),q=q,ic=d.get('icon'),il=il,slot=slot,arm=arm,ps=ps,arc=arc,fire=fire,int=it,hit=hit,cr=cr,sc=round(sc,1),cls=cls.group(1) if cls else None,raw=x[:260])
if __name__=='__main__':
    import sys
    for i in sys.argv[1:]: print(info(i))
