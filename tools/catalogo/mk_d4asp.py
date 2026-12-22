"""Aspects do D4 (itens lendários): nome EN/PT, classe, espaços permitidos e ícone."""
import json,re,sys
sys.path.insert(0,'.')
exec(open('mkcat.py').read().split('L=[];seen=set()')[0].split('# ---------- PoE 2')[0])
G=json.load(open('d4-tools.json'));E=json.load(open('/tmp/claude-0/s/760956131925/scratchpad/d4img/data.enus.json'));P=json.load(open('d4ptbr.json'))
CLS=['Sorcerer','Druid','Barbarian','Rogue','Necromancer','Spiritborn','Paladin','Warlock']
LAB={16:'elmo',17:'armadura',30:'calca',29:'botas',28:'luvas',19:'anel',26:'amuleto',0:'arma',15:'offhand',23:'offhand',31:'offhand',47:'offhand'}
CAT={0:'Ofensivo',1:'Defensivo',2:'Utilitário',3:'Recurso',4:'Mobilidade'}
def dcls(v):
    f=v.get('classFilter') or [];on=[CLS[i] for i,b in enumerate(f) if b and i<len(CLS)]
    return '' if len(on) in (0,len(f)) or len(on)>=7 else ','.join(on)
def clscode(k):
    m=re.match(r'legendary_([a-z]+)_',k);return {'barb':'Barbarian','sorc':'Sorcerer','druid':'Druid','rogue':'Rogue','necro':'Necromancer','spiritborn':'Spiritborn','paladin':'Paladin','warlock':'Warlock'}.get(m.group(1) if m else '','')
L=[];seen=set();drop=[]
for k,v in G['affixes'].items():
    if not k.startswith('legendary_'):continue
    e=E['affixes'].get(k) or {};p=P['affixes'].get(k) or {}
    en=(e.get('prefix','').strip()+' Aspect' if e.get('prefix') else ('Aspect '+e.get('suffix','').strip() if e.get('suffix') else '')).strip()
    pp=clean(p.get('prefix') or p.get('suffix') or '')
    bad=not en or en=='Aspect' or re.search(r'DNS|\[ph\]|\(ph\)|test|unused|placeholder',en+pp,re.I) or not pp or not v.get('icon') or v.get('icon')==3800
    if bad:drop.append(en);continue
    en=re.sub(r'\s+',' ',en);pt=re.sub(r'\s+',' ','Aspecto '+pp)
    if pt.lower().startswith('aspecto of') or re.search(r'\bof the\b|\bof\b',pp):drop.append(en);continue
    cats=sorted({LAB[l] for l in v.get('itemLabels',[]) if l in LAB})
    cl=dcls(v) or clscode(k)
    if (en,cl) in seen:continue
    seen.add((en,cl))
    L.append([en,pt,cl,'|'.join([','.join(cats),CAT.get(v.get('category'),'')]),'https://assets-ng.maxroll.gg/d4-tools/images/webp/%d.webp'%v['icon']])
print(len(L),'descartados',len(drop),drop[:12])
json.dump(L,open('d4asp.json','w'),ensure_ascii=False)
