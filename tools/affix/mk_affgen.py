"""Classifica os mods das builds PoE2/PoE1 em prefixo/sufixo e traduz para PT (textos oficiais do poe2db/poedb)."""
import json,re,html,glob,os,collections,sys
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
NUM=re.compile(r'\(?[\d.]+(?:–[\d.]+)?\)?')
def mv(f):
    s=open(f).read();i=s.index('new ModsView(')+13;d=0
    for j in range(i,len(s)):
        c=s[j]
        if c=='{':d+=1
        elif c=='}':
            d-=1
            if not d:break
    return json.loads(s[i:j+1])
def txt(h):
    h=re.sub(r'<span class="ndash">[^<]*</span>','–',h or '');h=re.sub(r'<br\s*/?>','\n',h);h=re.sub(r'<[^>]+>','',h)
    return re.sub(r'[ \t]+',' ',html.unescape(h)).strip()
def tpl(t):return NUM.sub('#',t.replace('—','–')).strip().lower()
def table(dirn,kinds):
    T=collections.defaultdict(lambda:[set(),collections.Counter()]);TP=collections.defaultdict(set)
    for f in glob.glob(S+dirn+'/*_us.html'):
        fp=f.replace('_us.html','_pt.html')
        if not os.path.exists(fp):continue
        try:U=mv(f);P=mv(fp)
        except Exception:continue
        page=os.path.basename(f)[:-8]
        for kind in kinds:
            u=U.get(kind) or [];p=P.get(kind) or []
            if len(u)!=len(p):continue
            for a,b in zip(u,p):
                g=str(a.get('ModGenerationTypeID'))
                if g not in('1','2'):continue
                el=txt(a.get('str')).split('\n');pl=txt(b.get('str')).split('\n')
                if len(el)!=len(pl):pl=[None]*len(el)
                for e,q in zip(el,pl):
                    k=tpl(e);T[k][0].add(int(g));TP[(page,k)].add(int(g))
                    if q:T[k][1][NUM.sub('#',q.replace('—','–')).strip()]+=1
    return T,TP
def fill(ptt,nums):
    out=ptt
    for n in nums:
        if '#' not in out:return None
        out=out.replace('#',n,1)
    return None if '#' in out else out
T2=table('p2mods',['normal','desecrated']);T1=table('p1mods',['normal'])
B2=json.load(open(C+'items/poe2-mods.json'))['b'];B1=json.load(open(C+'items/poe1-mods.json'))['b']
st=collections.Counter()
NOISE=re.compile(r'^(Prefix|Suffix|LevelReq|Sockets|Quality|Crafted|CatalystQuality|Catalyst|Item Level|Variant|Selected Variant|Unique ID|League|Has Alt Variant\w*):|^(Eater of Worlds|Searing Exarch|Shaper|Elder|Crusader|Hunter|Redeemer|Warlord|Fractured|Synthesised) Item$|^(Mirrored|Split|Unmodifiable)$')
def clean(o):
    L=o['mods'];out=[];imp=[];k=0;i=0
    while i<len(L):
        m=L[i];mm=re.match(r'^Implicits: (\d+)$',m)
        if mm:
            n=int(mm.group(1));imp+=[x for x in L[i+1:i+1+n] if not NOISE.search(x)];i+=1+n;continue
        if m=='Corrupted':o['corr']=1
        elif not NOISE.search(m):out.append(m)
        i+=1
    o['mods']=out
    if imp:o['imp']=(o.get('imp') or [])+[x for x in imp if x not in (o.get('imp') or [])]
def proc(o,T):
    if not isinstance(o.get('mods'),list):return
    clean(o)
    T,TP,B=T
    bn=o.get('en') or o['n'];bb=re.sub(r' \(.*\)$','',o.get('base') or '');page=B.get(bn) or B.get(bb)
    mg=[];mp=[]
    for m in o['mods']:
        if m.startswith('Runa:'):mg.append(0);mp.append('');continue
        k=tpl(m);e=T.get(k)
        if not e:mg.append(0);mp.append('');st['sem']+=1;continue
        gp=TP.get((page,k)) if page else None
        g=next(iter(gp)) if gp and len(gp)==1 else next(iter(e[0])) if len(e[0])==1 else 0
        mg.append(g);st['pre' if g==1 else 'suf' if g==2 else 'amb']+=1
        nums=[x.group(0).strip('()') for x in NUM.finditer(m.replace('—','–'))]
        pt=fill(e[1].most_common(1)[0][0],nums) if e[1] else None
        mp.append(pt or '')
    if any(mg):o['mg']=mg
    else:o.pop('mg',None)
    if any(mp):o['mp']=mp
    else:o.pop('mp',None)
def walk(o,T):
    if isinstance(o,dict):
        if isinstance(o.get('n'),str) and 'r' in o:
            if o.get('r')!='unique':proc(o,T)
            elif isinstance(o.get('mods'),list):clean(o)
            return
        for v in o.values():walk(v,T)
    elif isinstance(o,list):
        for v in o:walk(v,T)
for f in sorted(glob.glob(C+'builds/*.json'))+[C+'builds/eq/cyclone-duelist.json']+sorted(glob.glob(C+'builds/poe1/*.json')):
    if f.endswith('index.json'):continue
    d=json.load(open(f));T=(T1[0],T1[1],B1) if '/poe1/' in f else (T2[0],T2[1],B2)
    walk(d.get('eq',d) if '/poe1/' not in f else d,T)
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(dict(st))
