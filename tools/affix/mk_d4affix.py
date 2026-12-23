"""Planner D4: atributos (afixos) que cada tipo de item pode ter e têmperas, em PT e EN (dados do planner do Maxroll)."""
import json,re,sys,os
S='/tmp/claude-0/s/760956131925/scratchpad/';sys.path.insert(0,S+'d4');import affx as X
G=X.G;A=G['affixes']
def tx(nid,L=None):
    t,_=X.affix_text(nid,[1],L)
    return re.sub(r'\d+(?:\.\d+)?','#',t) if t else ''
def cm(v):return sum(1<<i for i,b in enumerate(v.get('classFilter') or []) if b)
ROW={};OUT=[]
def row(k):
    if k in ROW:return ROW[k]
    v=A.get(k)
    if not v:return None
    pt=tx(v['id'],X.PT);en=tx(v['id'])
    if not (pt or en):return None
    ROW[k]=len(OUT);OUT.append([k,pt or en,en,cm(v),v['itemLabels']]);return ROW[k]
for k,v in A.items():
    if (v['flags']==1027 and v['magicType']==0) or (k.startswith('Talisman_') and v['flags'] in (1796,772) and v['magicType'] in (0,1)):row(k)
NA=len(OUT)
T=[]
PTR=X.PT.get('temperingRecipes') or [];ENR=X.E.get('temperingRecipes') or []
for i,r in enumerate(G['temperingRecipes']):
    top=r['tiers'][-1] if r.get('tiers') else []
    ids=[x for x in (row(k) for k in top) if x is not None]
    if not ids:continue
    en=(ENR[i] or {}).get('name','') if i<len(ENR) else '';pt=(PTR[i] or {}).get('name','') if i<len(PTR) else ''
    T.append([pt or en,en,r.get('group',''),cm(r),ids])
TY={k:v['itemLabels'] for k,v in G['itemTypes'].items() if v.get('itemLabels') and min(v['itemLabels'])>=0}
o='/home/user/cyclone-duelist-estudo/items/d4-affix.json'
TG={k:v.get('itemLabels',[]) for k,v in G['temperingGroups'].items()}
json.dump({'v':1,'a':OUT,'na':NA,'t':T,'ty':TY,'tg':TG},open(o,'w'),ensure_ascii=False,separators=(',',':'))
print('afixos',NA,'linhas totais',len(OUT),'receitas',len(T),'KB',os.path.getsize(o)//1024)
print(T[0][:3],[OUT[i][1] for i in T[0][4]])
print([OUT[i][1] for i in range(0,NA,40)])
