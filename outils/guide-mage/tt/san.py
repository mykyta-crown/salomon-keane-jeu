import json,re,os,sys,html
from html.parser import HTMLParser
s=open('/home/user/salomon-keane-jeu/reports/guide-mage-tim-jedusor.html').read()
IT=json.loads(re.search(r'id="idata">(.*?)</script>',s,re.S).group(1))
Q=json.load(open('../quest/meta.json'))
FR={'16698':'Masque de Brume-funeste','14316':'Espauliers célestes de courroux glacial'}
for k,v in IT.items(): FR[k]=v['n']
for k,v in Q.items():
    if not v[0].startswith('['): FR.setdefault(k,v[0])
OK={'table','tr','td','th','br','span','b','div','i'}
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.o=[]; s.st=[]; s.skip=0
    def handle_starttag(s,t,a):
        a=dict(a); c=a.get('class','') or ''
        if s.skip: 
            if t=='div': s.skip+=1
            return
        if t=='div' and ('whtt-sellprice' in c): s.skip=1; return
        if t not in OK: s.st.append(None); return
        cl=' '.join(x for x in c.split() if re.fullmatch(r'q\d?|indent',x))
        if t=='br': s.o.append('<br>'); return
        s.st.append(t); s.o.append(f'<{t}'+(f' class="{cl}"' if cl else '')+'>')
    handle_startendtag=lambda s,t,a: s.handle_starttag(t,a) if t=='br' else None
    def handle_endtag(s,t):
        if s.skip:
            if t=='div': s.skip-=1
            return
        if t=='br': return
        if t not in OK: return
        s.o.append(f'</{t}>')
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
    def handle_entityref(s,n):
        if not s.skip: s.o.append(f'&{n};')
    def handle_charref(s,n):
        if not s.skip: s.o.append(f'&#{n};')
out={}
for f in sorted(os.listdir('raw')):
    id=f[:-5]; d=json.load(open('raw/'+f)); t=d['tooltip']
    t=re.sub(r'<!--.*?-->','',t,flags=re.S)
    t=re.sub(r'<br\s*/?>\s*Durabilité \d+ / \d+','',t)
    p=P(); p.feed(t); h=''.join(p.o)
    name=d['name']
    if name.startswith('[') and id in FR:
        h=h.replace(html.escape(name,quote=False),FR[id]).replace(name,FR[id])
    elif name.startswith('['):
        h=h.replace(name,name.strip('[]'))
    h=re.sub(r'(<br>)+(</td>)',r'\2',h)
    h=re.sub(r'\[([^\]]*)\]',r'\1',h)
    h=re.sub(r'<br><span>\(\d\) Set : </span>','',h)
    h=h.replace('Dépouillé sur:','Butin de :').replace('Chance de Butin:','Chance de butin :')
    if 'Grande tenue de Brume-funeste (0/8)' in h:
        h=h.replace('(0/8)','(4/8)')
        for n in ['Ceinture','Brassards','Masque','Protège-mains']:
            h=h.replace(f'<span>{n} de Brume-funeste</span>',f'<span class="on">{n} de Brume-funeste</span>')
        h=re.sub(r'<span>(\((?:2|3|4)\) Set :)',r'<span class="on">\1',h)
    out[id]=h
json.dump(out,open('tt.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(out),len(json.dumps(out,ensure_ascii=False)))
print(out['13964']); print(out['16698'][:900])
print([k for k,v in out.items() if '[' in v])
