"""Ícones dos itens de PoE 1: imagem do poedb (og:image), com cache."""
import json,re,os,time,urllib.request,urllib.parse
C='/tmp/claude-0/s/760956131925/scratchpad/p1ico/'
os.makedirs(C,exist_ok=True)
CJ=C+'map.json';M=json.load(open(CJ)) if os.path.exists(CJ) else {}
def og(name):
    k='q:'+name
    if k in M: return M[k]
    u='https://poedb.tw/us/'+urllib.parse.quote(name.replace(' ','_').replace("'",''))
    try:
        h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (fan site item icons)'}),timeout=20).read().decode('utf-8','ignore')
        m=re.search(r'<meta property="og:image" content="([^"]+)"',h);t=re.search(r'<meta property="og:title" content="([^"]+)"',h)
        v=m.group(1) if m and '/2DItems/' in m.group(1) else None
    except Exception as e: v=None
    M[k]=v;time.sleep(.35);return v
def find(it):
    it['en']=re.sub(r'\s*\([^)]*\)$','',it['en'])
    if it['r']=='unique':
        v=og(re.sub(r'^Foulborn ','',it['n']))
        if v: return v
        return og(it['en'])
    n=it['en'] if it['r']!='magic' else it['n']
    v=og(n)
    if v: return v
    w=n.split(' of ')[0].split()
    for i in range(0,len(w)):
        v=og(' '.join(w[i:]))
        if v: it['en']=' '.join(w[i:]);return v
    return None
E=json.load(open('/tmp/claude-0/s/760956131925/scratchpad/p1eq.json'))
miss=[];tot=0
def walk(o):
    global tot
    if isinstance(o,dict):
        if 'n' in o and 'r' in o:
            tot+=1;u=find(o)
            if u:o['ico']=u
            else: miss.append(o['n'])
        else:[walk(v) for v in o.values()]
    elif isinstance(o,list):[walk(v) for v in o]
walk(E)
json.dump(M,open(CJ,'w'));json.dump(E,open('/tmp/claude-0/s/760956131925/scratchpad/p1eq.json','w'),ensure_ascii=False)
print('itens',tot,'sem icone',len(miss),sorted(set(miss))[:40])
