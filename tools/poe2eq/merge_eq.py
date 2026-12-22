"""Põe o equipamento (builds/eq/<id>.json) dentro de builds/<id>.json (campo 'eq') e apaga o arquivo separado.
A Cyclone tem página própria e continua com builds/eq/cyclone-duelist.json."""
import json,glob,os
C='/home/user/cyclone-duelist-estudo/builds/'
n=0
for f in glob.glob(C+'eq/*.json'):
    i=os.path.basename(f)[:-5];b=C+i+'.json'
    if i=='cyclone-duelist' or not os.path.exists(b):continue
    d=json.load(open(b));d['eq']=json.load(open(f))
    # mesmas abas da página da build (quando o número de fases bate)
    if len(d['eq'].get('fases',[]))==len(d.get('fases',[])):
        for e,x in zip(d['eq']['fases'],d['fases']):e['t']=x['tab']
    json.dump(d,open(b,'w'),ensure_ascii=False,separators=(',',':'));os.remove(f);n+=1
print('juntados',n,'restam',os.listdir(C+'eq'))
