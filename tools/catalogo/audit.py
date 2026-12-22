import json,glob,collections,sys
from PIL import Image, ImageChops, ImageStat
S='/tmp/claude-0/s/760956131925/scratchpad/cat/'
C=json.load(open(S+'catraw.json'));U={a:S+b for a,b in (l.rsplit(' ',1) for l in open(S+'urls.txt').read().splitlines())}
def norm(im):
    im=im.convert('RGBA');bb=im.getbbox()
    if bb:im=im.crop(bb)
    bg=Image.new('RGBA',im.size,(0,0,0,255));bg.alpha_composite(im)
    return bg.convert('L').resize((12,24) if im.height>im.width*1.4 else (16,16),Image.BILINEAR),im.width/im.height
def dist(a,b):
    (x,ra),(y,rb)=norm(a),norm(b)
    if x.size!=y.size:return 99
    return ImageStat.Stat(ImageChops.difference(x,y)).mean[0]
def catidx(g):
    D=collections.defaultdict(list)
    for x in C[g]:
        if x[4].startswith('http'):D[x[0].lower()].append(U[x[4]])
    return D
out=[]
# PoE2
A=Image.open('icons/p2i-atlas.webp');T=80;cols=16;I=catidx('poe2')
seen={}
for f in glob.glob('builds/*.json')+glob.glob('builds/eq/*.json'):
    b=json.load(open(f))
    if not isinstance(b,dict):continue
    e=b.get('eq')
    if not e:continue
    for fa in e['fases']:
        for st in fa.get('sets',[]):
            for sl,it in st['slots'].items():
                for o in (it if isinstance(it,list) else [it]):
                    if not isinstance(o,dict) or 'si' not in o:continue
                    key=o.get('en') or '';k2=(key,o['si'])
                    if k2 in seen:seen[k2][1].add(b.get('id',f));continue
                    cands=I.get(key.lower())
                    if not cands and o.get('base'):
                        bn=o['base'].split('(')[-1].rstrip(')').strip().lower();cands=I.get(bn)
                    i=o['si'];cell=A.crop(((i%cols)*T,(i//cols)*T,(i%cols+1)*T,(i//cols+1)*T))
                    d=min((dist(cell,Image.open(c)) for c in cands),default=None) if cands else None
                    seen[k2]=[(key,o.get('n'),o.get('r'),i,d),{b.get('id',f)}]
R=[v[0]+(sorted(v[1]),) for v in seen.values()]
print('PoE2 itens distintos',len(R),' sem par no catálogo',sum(1 for r in R if r[4] is None))
R.sort(key=lambda r:-(r[4] if r[4] is not None else -1))
for r in R[:25]:print('  %.1f'%r[4] if r[4] is not None else '  -',r[:4],r[5][:2])
json.dump(R,open(S+'audit_p2.json','w'),ensure_ascii=False)
