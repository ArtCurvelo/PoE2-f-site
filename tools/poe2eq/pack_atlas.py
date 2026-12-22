"""Junta icons/p2i/*.webp num sprite (icons/p2i-atlas.webp) e troca 'ico' por 'si' em builds/eq/*.json."""
import json,glob,os
from PIL import Image
C='/home/user/cyclone-duelist-estudo/';os.chdir(C)
T=80;fs=sorted(glob.glob('icons/p2i/*.webp'));cols=16;rows=(len(fs)+cols-1)//cols
A=Image.new('RGBA',(cols*T,rows*T),(0,0,0,0));idx={}
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGBA');im.thumbnail((T,T),Image.LANCZOS)
    A.paste(im,((i%cols)*T+(T-im.width)//2,(i//cols)*T+(T-im.height)//2));idx['icons/p2i/'+os.path.basename(f)]=i
A.save('icons/p2i-atlas.webp','WEBP',quality=80,method=6)
def fix(o):
    if isinstance(o,dict):
        if o.get('ico') in idx:o['si']=idx[o['ico']];del o['ico']
        for v in o.values():fix(v)
    elif isinstance(o,list):
        for v in o:fix(v)
for f in glob.glob('builds/eq/*.json'):
    d=json.load(open(f));fix(d);d['atlas']={'f':'icons/p2i-atlas.webp','c':cols,'r':rows,'t':T}
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(len(fs),'ícones no sprite')
