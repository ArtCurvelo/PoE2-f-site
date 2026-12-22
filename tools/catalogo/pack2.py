import json,hashlib,os,math,sys
from PIL import Image
OUT=sys.argv[1] if len(sys.argv)>1 else '/home/user/cyclone-duelist-estudo/'
GAMES=sys.argv[2].split(',') if len(sys.argv)>2 else ['poe2','poe1','d4','d2']
C=json.load(open(sys.argv[3] if len(sys.argv)>3 else 'catraw.json'));U=dict(l.rsplit(' ',1) for l in open('urls.txt').read().splitlines())
T=64;COLS=20;PER=400
os.makedirs(OUT+'items',exist_ok=True);os.makedirs(OUT+'icons/cat',exist_ok=True)
for g in GAMES:
    L=C[g];hidx={};files=[]
    for x in L:
        f=U.get(x[4]) if x[4].startswith('http') else (x[4] if os.path.exists(x[4]) else None)
        if not f:x.append(-1);continue
        h=hashlib.md5(open(f,'rb').read()).hexdigest()
        if h not in hidx:hidx[h]=len(files);files.append(f)
        x.append(hidx[h])
    sheets=math.ceil(len(files)/PER)
    for s in range(sheets):
        part=files[s*PER:(s+1)*PER];rows=math.ceil(len(part)/COLS)
        A=Image.new('RGBA',(COLS*T,rows*T),(0,0,0,0))
        for i,f in enumerate(part):
            im=Image.open(f).convert('RGBA');bb=im.getbbox()
            if bb:im=im.crop(bb)
            im.thumbnail((T-4,T-4),Image.LANCZOS)
            A.paste(im,((i%COLS)*T+(T-im.width)//2,(i//COLS)*T+(T-im.height)//2),im)
        A.save(f'{OUT}icons/cat/{g}-{s}.webp','WEBP',quality=82,method=6)
    # [en, pt, cat, r, sub, cls, icon]
    it=[[x[0],x[1] if x[1]!=x[0] else '',x[2],x[3],x[5],x[6],x[7]] for x in L]
    it.sort(key=lambda r:(r[2],{'mythic':0,'unique':1,'set':2,'runeword':3,'aspect':4,'base':5}.get(r[3],6),(r[1] or r[0]).lower()))
    D={'v':1,'t':T,'cols':COLS,'per':PER,'sh':[f'icons/cat/{g}-{s}.webp' for s in range(sheets)],'it':it}
    json.dump(D,open(f'{OUT}items/{g}.json','w'),ensure_ascii=False,separators=(',',':'))
    sz=sum(os.path.getsize(f'{OUT}icons/cat/{g}-{s}.webp') for s in range(sheets))
    print(g,len(it),'ícones',len(files),'folhas',sheets,'%.0fKB'%(sz/1024),'json %.0fKB'%(os.path.getsize(f'{OUT}items/{g}.json')/1024))
