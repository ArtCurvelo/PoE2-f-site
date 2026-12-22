"""Equipamento completo (todas as fases e sets) das builds PoE2 do Maxroll. Saída: eq/<id>.json"""
import json,glob,os,re,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import import_poe2 as I
B='/home/user/cyclone-duelist-estudo/builds/'
H=os.path.dirname(os.path.abspath(__file__))
os.makedirs(H+'/eq',exist_ok=True)
SL={'Weapon':'w1','Offhand':'w2','Helm':'hm','BodyArmour':'bd','Gloves':'gl','Boots':'bo','Belt':'bt','Amulet':'am','Ring':'r1','Ring2':'r2'}
EXTRA=['Flask1','Flask2','Charm1','Charm2','Charm3']
names=set()
def conv(it):
    x=I.item(it);r=it.get('rarity','normal')
    o={'n':x['name'],'base':x['base'],'r':'unique' if x['u'] else r,'mods':x['lines'][:12]}
    if x['runes']:o['runes']=x['runes']
    if x['socks']:o['socks']=x['socks']
    names.update([x['name'],x['base']]+x['socks'])
    return o
for f in sorted(glob.glob(B+'*.json')):
    if f.endswith('index.json'):continue
    b=json.load(open(f));pl=b.get('planner') or ''
    if 'maxroll' not in pl:continue
    pid=pl.rstrip('/').split('/')[-1];p=H+f'/fresh/p_{pid}.json'
    if not os.path.exists(p):subprocess.run(['curl','-s','-f','-o',p,f'https://planners.maxroll.gg/profiles/poe2/{pid}'],check=True)
    d=json.load(open(p));data=json.loads(d['data']) if isinstance(d.get('data'),str) else d.get('data',d)
    IT=data['items'];ph=[]
    for pr in data['profiles']:
        sets=[]
        for k,v in enumerate(pr['equipment']['variants']):
            g=lambda s:conv(IT[str(v['items'][s])]) if s in v['items'] and str(v['items'][s]) in IT else None
            slots={SL[s]:g(s) for s in SL if g(s)}
            swap=[{'t':'Set 1','slots':{k2:slots.pop(k2) for k2 in ('w1','w2') if k2 in slots}}]
            w3,o3=g('Weapon2'),g('Offhand2')
            if w3 or o3:swap.append({'t':'Set 2','slots':{k2:x for k2,x in (('w1',w3),('w2',o3)) if x}})
            extra=[g(s) for s in EXTRA if g(s)]
            nm=(v.get('name') or '').strip() or ('Set %d'%(k+1))
            sets.append({'t':nm,'slots':slots,'swap':swap if len(swap)>1 or swap[0]['slots'] else [],'extra':extra})
        ph.append({'t':pr['name'].strip(),'lv':pr.get('level'),'sets':sets})
    json.dump({'id':b['id'],'src':'maxroll','planner':pl,'fases':ph},open(H+f'/eq/{b["id"]}.json','w'),ensure_ascii=False)
    print(b['id'],[(x['t'],[s['t'] for s in x['sets']]) for x in ph])
json.dump(sorted(n for n in names if n),open(H+'/eq/names_maxroll.json','w'),ensure_ascii=False)
print('nomes',len(names))
