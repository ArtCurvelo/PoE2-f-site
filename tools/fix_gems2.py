"""Segunda passada: gemas sem nome PT/ícone -> página do poe2db em PT (nome e og:image); ícone vai para o fim do atlas."""
import json,glob,os,re,sys,hashlib,subprocess
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
sys.path.insert(0,S+'mxr');import names_p2 as NP
from PIL import Image
files=[f for f in glob.glob(C+'builds/*.json') if not f.endswith('index.json')]
BB={f:json.load(open(f)) for f in files}
def objs():
    for f,b in BB.items():
        for ph in (b.get('eq') or {}).get('fases',[]):
            for st in ph.get('gems',[]):
                for g in st['g']:
                    for o in [g['s']]+g['sup']:yield o
need=sorted({o['en'] for o in objs() if not o.get('n') or o.get('si') is None})
INFO={}
for en in need:
    if en.startswith(('Spectre: ','Companion: ')) or en in ('Companion',):continue
    v=NP.fetch(en)
    if v and v.get('pt'):INFO[en]=v
NP.json.dump(NP.C,open(NP.CACHE,'w'),ensure_ascii=False)
A=Image.open(C+'icons/p2g-atlas.webp').convert('RGBA');T=48;cols=A.width//T
used=max(o.get('si',-1) for o in objs());nxt=used+1;URLI={}
for en,v in INFO.items():
    u=v.get('img')
    if u and u not in URLI:
        p=S+'mxr/gi/'+hashlib.md5(u.encode()).hexdigest()+'.img'
        if not os.path.exists(p):subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',p,u])
        try:im=Image.open(p).convert('RGBA')
        except Exception:continue
        rows=(nxt+1+cols-1)//cols
        if rows*T>A.height:
            B=Image.new('RGBA',(A.width,rows*T),(0,0,0,0));B.paste(A,(0,0));A=B
        im.thumbnail((T,T),Image.LANCZOS);A.paste(im,((nxt%cols)*T+(T-im.width)//2,(nxt//cols)*T+(T-im.height)//2));URLI[u]=nxt;nxt+=1
n=0
for o in objs():
    v=INFO.get(o['en'])
    if not v:continue
    if not o.get('n') and v['pt']!=o['en']:o['n']=v['pt'];n+=1
    if o.get('si') is None and v.get('img') in URLI:o['si']=URLI[v['img']]
A.save(C+'icons/p2g-atlas.webp','WEBP',quality=82,method=6)
for f,b in BB.items():
    if b.get('eq'):b['eq']['gatlas']={'f':'icons/p2g-atlas.webp','c':cols,'r':A.height//T}
    json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'))
cy=json.load(open(C+'builds/eq/cyclone-duelist.json'));cy['gatlas']={'f':'icons/p2g-atlas.webp','c':cols,'r':A.height//T};json.dump(cy,open(C+'builds/eq/cyclone-duelist.json','w'),ensure_ascii=False,separators=(',',':'))
left=sorted({o['en'] for o in objs() if not o.get('n')})
print('achei',len(INFO),'de',len(need),'| nomes PT novos',n,'| ícones novos',len(URLI),'| atlas',A.size)
print('ainda sem PT:',left)
