"""Runas/soul cores/ídolos nos itens das builds PoE2 (Maxroll): item.sk=[[rótulo PT (EN), ícone]]"""
import json,glob,sys,os,collections
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
sys.path.insert(0,S+'mxr');import import_poe2 as I
M=json.load(open(S+'rn/map.json'))
def lab(sid):
    if not isinstance(sid,str):return ['Engaste vazio','']
    v=M.get(sid)
    if not v:return None
    pt=v.get('pt');en=v['en']
    return [f'{pt} ({en})' if pt and pt!=en else en, 'icons/p2r/'+v['href'].lower()+'.webp' if v.get('img') else '']
def key(n,mods):return (n,tuple(mods))
USED=set();stat=collections.Counter()
for f in sorted(glob.glob(C+'builds/*.json')):
    if f.endswith('index.json'):continue
    b=json.load(open(f));pl=b.get('planner') or '';eq=b.get('eq')
    if not eq or 'maxroll' not in pl:continue
    pid=pl.rstrip('/').split('/')[-1];p=S+f'mxr/fresh/p_{pid}.json'
    if not os.path.exists(p):stat['sem_perfil']+=1;continue
    d=json.load(open(p));d=json.loads(d['data']) if isinstance(d.get('data'),str) else d['data']
    K={}
    for it in d['items'].values():
        so=it.get('sockets') or []
        if not so:continue
        x=I.item(it);mods=x['lines'][:12]+['Runa: '+r for r in x['runes']]
        L=[lab(s) for s in so]
        if any(l is None for l in L):stat['id_desconhecido']+=1;continue
        K.setdefault(key(x['name'],mods),L);K.setdefault((x['name'],None),L)
    def walk(o):
        if isinstance(o,dict):
            if 'n' in o and 'r' in o and isinstance(o.get('n'),str):
                n=o.get('en') or o['n'];mods=o.get('mods') or []
                L=K.get(key(n,mods)) or (K.get((n,None)) if o['r']=='unique' or any(m.startswith('Runa:') for m in mods) else None)
                if L:
                    o['sk']=L;stat['itens']+=1;[USED.add(l[1]) for l in L if l[1]]
                elif any(m.startswith('Runa:') for m in mods):stat['runa_sem_match']+=1
                return
            for v in o.values():walk(v)
        elif isinstance(o,list):
            for v in o:walk(v)
    walk(eq);stat['builds']+=1
    json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print(dict(stat));json.dump(sorted(USED),open(S+'rn/used.json','w'))
