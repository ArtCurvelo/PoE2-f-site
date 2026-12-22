"""Gera as ascendências do PoE 2 (todas) para tree-data.json 'ascs' + PT em pt-tree.json + ícones no atlas da árvore.
Fonte: tree oficial (tree_us.json) e páginas PT do poe2db (nome PT, efeitos PT, ícone)."""
import json,re,os,subprocess,time,html,sys
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
T=json.load(open(S+'dl/tree_us.json'));N=T['nodes']
D=json.load(open(C+'tree-data.json'));P=json.load(open(C+'pt-tree.json'))
names={}
for c in T['classes']:
    for i,a in enumerate(c.get('ascendancies') or []):
        nm=a.get('name') if isinstance(a,dict) else a
        if nm:names[c['name']+str(i+1)]=(nm,c['name'])
norm=lambda x:re.sub(r'[^a-z0-9]','',html.unescape(x).lower())
NUM=re.compile(r'\d+(?:\.\d+)?')
clean=lambda s:re.sub(r'\[([^\]|]*\|)?([^\]]*)\]',r'\2',s)
def page(nm):
    f=S+'ascpt/'+nm.replace(' ','_')+'.html'
    if not os.path.exists(f) or os.path.getsize(f)<5000:
        subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',f,'https://poe2db.tw/pt/'+nm.replace(' ','_')]);time.sleep(.4)
    s=open(f,errors='ignore').read();cards=[]
    for ch in s.split('passive-icon-container')[1:]:
        m=re.search(r'href="/pt/([^"]+)"',ch);im=re.search(r'<img[^>]*src="([^"]+)"',ch);pn=re.search(r'class="PassiveSkills"[^>]*>([^<]+)</a>',ch)
        if not(m and pn):continue
        st=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x)).replace('ㅤ','')).strip() for x in re.findall(r'<div class="(?:implicitMod|explicitMod)">(.*?)</div>',ch,re.S)]
        cards.append((norm(m.group(1).replace('_',' ')),html.unescape(pn.group(1)).strip(),[x for x in st if x],im.group(1) if im else None))
    return cards
icons=[];ICO={}
ascs={};nPT=0;tot=0;miss=[]
for aid,(anm,cls) in names.items():
    an={k:v for k,v in N.items() if isinstance(v,dict) and v.get('ascendancyName')==aid and 'x' in v}
    if not an:continue
    cards=page(anm);by={}
    for c in cards:by.setdefault(c[0],[]).append(c)
    nodes=[];edges=[]
    for k,v in an.items():
        typ=5 if v.get('isAscendancyStart') else 2 if v.get('isKeystone') else 1 if v.get('isNotable') else 3 if v.get('isJewelSocket') else 0
        st=[clean(x) for x in v.get('stats',[])];en=v.get('name','');tot+=1
        cand=by.get(norm(en),[])
        if len(cand)>1:
            nn=NUM.findall(' '.join(st));c2=[c for c in cand if NUM.findall(' '.join(c[2]))==nn];cand=c2 or cand
        ico=-1
        if cand:
            c=cand[0]
            if str(k) not in P or k in ('46444',):pass
            P.setdefault(str(k),[c[1],c[2] if c[2] else st]);nPT+=1
            if c[3]:
                if c[3] not in ICO:ICO[c[3]]=len(icons);icons.append(c[3])
                ico=ICO[c[3]]
        else:miss.append((anm,en))
        nodes.append([int(k),round(v['x']),round(v['y']),typ,[en,st],ico])
        for o in v.get('out',[]):
            if o in an:edges.append([int(k),int(o)])
    ascs[anm]={'c':cls,'n':nodes,'e':edges}
print('ascendências',len(ascs),'nós',tot,'com PT',nPT,'ícones',len(icons));print('sem PT:',miss[:30],len(miss))
json.dump({'ascs':ascs,'icons':icons},open(S+'ascpt/asc_raw.json','w'),ensure_ascii=False)
json.dump(P,open(S+'ascpt/pt-tree.new.json','w'),ensure_ascii=False,separators=(',',':'))
