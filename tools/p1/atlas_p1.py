"""Junta os ícones de PoE 1 num atlas e grava o equipamento (eq) nas builds."""
import json,os,urllib.request,hashlib,time
from PIL import Image
S='/tmp/claude-0/s/760956131925/scratchpad/';SITE='/home/user/cyclone-duelist-estudo/'
E=json.load(open(S+'p1eq.json'));U=[]
def walk(o):
    if isinstance(o,dict):
        if o.get('ico') and o['ico'] not in U:U.append(o['ico'])
        [walk(v) for v in o.values()]
    elif isinstance(o,list):[walk(v) for v in o]
walk(E)
D=S+'p1ico/img/';os.makedirs(D,exist_ok=True)
for u in U:
    f=D+hashlib.md5(u.encode()).hexdigest()+'.webp'
    if not os.path.exists(f):
        open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read());time.sleep(.2)
CS=96;COLS=16;rows=(len(U)+COLS-1)//COLS
A=Image.new('RGBA',(CS*COLS,CS*rows),(0,0,0,0));idx={}
for i,u in enumerate(U):
    im=Image.open(D+hashlib.md5(u.encode()).hexdigest()+'.webp').convert('RGBA');im.thumbnail((CS-4,CS-4),Image.LANCZOS)
    A.paste(im,((i%COLS)*CS+(CS-im.width)//2,(i//COLS)*CS+(CS-im.height)//2),im);idx[u]=i
A.save(SITE+'icons/p1i-atlas.webp','WEBP',quality=82,method=6)
def put(o):
    if isinstance(o,dict):
        if o.get('ico') in idx: o['si']=idx[o.pop('ico')]
        [put(v) for v in o.values()]
    elif isinstance(o,list):[put(v) for v in o]
put(E)
for bid,fs in E.items():
    for f in fs:
        for s in f['sets']: s['swap']=s['swap'][:2]
    p=SITE+f'builds/poe1/{bid}.json';b=json.load(open(p))
    b['eq']={'id':bid,'game':'poe1','src':'maxroll','fases':fs,'atlas':{'f':'icons/p1i-atlas.webp','c':COLS,'r':rows}}
    json.dump(b,open(p,'w'),ensure_ascii=False,separators=(',',':'))
print(len(U),'ícones',len(E),'builds')
