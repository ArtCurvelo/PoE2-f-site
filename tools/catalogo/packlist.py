"""Empacota uma lista [en,pt,cls,tag,url] em items/<nome>.json + icons/cat/<nome>-N.webp."""
import json,hashlib,os,math,sys,subprocess
from PIL import Image
OUT='/home/user/cyclone-duelist-estudo/'
def pack(name,L,T=56,COLS=20,PER=400,circle=False):
    files=[];hidx={};rows=[]
    for x in L:
        u=x[4];f='img/'+hashlib.md5(u.encode()).hexdigest() if u.startswith('http') else u
        if u.startswith('http') and not (os.path.exists(f) and os.path.getsize(f)):
            subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',f,u])
        if not os.path.exists(f):rows.append(x[:4]+[-1]);continue
        h=hashlib.md5(open(f,'rb').read()).hexdigest()
        if h not in hidx:hidx[h]=len(files);files.append(f)
        rows.append(x[:4]+[hidx[h]])
    n=math.ceil(len(files)/PER)
    for s in range(n):
        part=files[s*PER:(s+1)*PER];R=math.ceil(len(part)/COLS);A=Image.new('RGBA',(COLS*T,R*T),(0,0,0,0))
        for i,f in enumerate(part):
            im=Image.open(f).convert('RGBA');bb=im.getbbox()
            if bb and not circle:im=im.crop(bb)
            im.thumbnail((T,T),Image.LANCZOS);A.paste(im,((i%COLS)*T+(T-im.width)//2,(i//COLS)*T+(T-im.height)//2),im)
        A.save(f'{OUT}icons/cat/{name}-{s}.webp','WEBP',quality=84,method=6)
    D={'v':1,'t':T,'cols':COLS,'per':PER,'sh':[f'icons/cat/{name}-{s}.webp' for s in range(n)],'it':rows}
    json.dump(D,open(f'{OUT}items/{name}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(name,len(rows),'ícones',len(files),'sem ícone',sum(1 for r in rows if r[4]<0))
if __name__=='__main__':
    L=[x for x in json.load(open('d4sk_raw.json')) if not x[2].startswith('Mercenary')]
    for x in L:x[2]=x[2].replace('_NEW','')
    pack('d4-skills',L,circle=True)
