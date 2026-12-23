"""Complementa as builds de D4 com dados do perfil do Maxroll:
itens (ícone, tipo, poder do único, aspect, set, onde dropa), ícones da barra e a skill tree.
Gera também builds/d4/tree/<Classe>.json com o desenho da árvore de cada classe.
Ícones: assets-ng.maxroll.gg/d4-tools/images/webp/<id>.webp, salvos em icons/d4i/."""
import json,re,os,sys,glob,subprocess,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from affx import item_extra
S='/tmp/claude-0/s/760956131925/scratchpad/'
OUT='/home/user/cyclone-duelist-estudo/'
G=json.load(open(S+'d4img/data.min.json'));E=json.load(open(S+'d4img/data.enus.json'))
BL=json.load(open(S+'d4/bossloot.json'))
R=G['skillTreeRewards']
ICON_URL='https://assets-ng.maxroll.gg/d4-tools/images/webp/%s.webp'
need=set()
def ico(i):
    if not i: return ''
    need.add(int(i));return 'icons/d4i/%d.webp'%int(i)

# ---------- texto dos tooltips ----------
def fmt(s,vals=None):
    """Tira as marcações do jogo e troca os valores pelo número do perfil quando dá."""
    if not s: return ''
    s=re.sub(r'\{if:[^}]*\}.*?\{/if\}','',s,flags=re.S)
    def val(m):
        expr,f=m.group(1),m.group(2)
        mm=re.fullmatch(r'Affix_Value_(\d)(\*100)?',expr.strip())
        if mm and vals and len(vals)>=int(mm.group(1)):
            v=vals[int(mm.group(1))-1]*(100 if mm.group(2) else 1)
            v=round(v,1);v=int(v) if v==int(v) else v
            return f'{v}{"%" if "%" in f else ""}'
        return '#'+('%' if '%' in f else '')
    s=re.sub(r'\[([^\]|]*)\|([^\]|]*)\|?[^\]]*\]',val,s)
    s=re.sub(r'\{icon:[^}]*\}','•',s)
    s=re.sub(r'\{/?[a-z_]+[^}]*\}','',s)
    s=s.replace('\\[x\\]','[x]').replace('\r','')
    s=re.sub(r'[ \t]+',' ',s);s=re.sub(r'\n\s*\n+','\n',s)
    return s.strip()

# ---------- de onde vem cada único ----------
FAM={'Varshan':'Echo of Varshan','Grigoire':'Grigoire, The Galvanic Saint','BeastInIce':'The Beast in the Ice','BeastInTheIce':'The Beast in the Ice','Zir':'Lord Zir','Urivar':'Urivar','Duriel':'Duriel, King of Maggots','Andariel':'Andariel','Harbinger':'Harbinger of Hatred','Butcher':'The Butcher','Astaroth':'Astaroth','Bartuc':'Bartuc','Belial':'Belial, Lord of Lies'}
TRO={v:k for k,v in {}.items()}
BOSS_TRO={'Echo of Varshan':'Malignant Heart','Grigoire, The Galvanic Saint':'Living Steel','The Beast in the Ice':'Distilled Fear','Lord Zir':'Exquisite Blood','Urivar':"Judicator's Mask",'Duriel, King of Maggots':'Shard of Agony','Andariel':'Pincushioned Doll','Harbinger of Hatred':'Abhorrent Heart','The Butcher':'Fresh Meat','Astaroth':'Ash of the Charred Duke','Bartuc':'Chaotic Essence'}
GREATER={'Duriel, King of Maggots','Andariel','Harbinger of Hatred','The Butcher','Belial, Lord of Lies'}
MYN=' Também pode virar Mythic (Único Mítico): no Horadric Cube, use a versão Ancestral com 900 de Item Power e 5 Resplendent Sparks (só 1 Mythic feito no cubo fica equipado por vez).'
def source(name):
    r=_source(name)
    if r['k']!='mythic': r['t']+=MYN
    return r
def _source(name):
    m=BL['myth'].get(name)
    u=BL['u'].get(name)
    if m:
        t='Mythic: qualquer chefe de Lair pode dropar, mas é raro.'
        if u:t+=f' Tem mais chance com {u["boss"]}.'
        return {'k':'mythic','b':u['boss'] if u else '','t':t+' Também dá para fazer no Horadric Cube.'}
    if u:
        b=u['boss'];key='Greater Lair Key' if b in GREATER else 'Lair Key'
        t=f'Dropa com mais chance do chefe {b} (precisa de {key}, Torment 1 ou mais).'
        if b in BOSS_TRO:t+=f' O Boss Trophy dele ({BOSS_TRO[b]}) vira este único no Horadric Cube.'
        return {'k':'boss','b':b,'t':t}
    if name in BL['nonboss']:
        return {'k':'random','t':'Não tem chefe fixo: drop aleatório. O jeito mais rápido é transformar um item Common do mesmo tipo neste único no Horadric Cube.'}
    if name in BL['s15']:
        return {'k':'unknown','t':'Único novo: o Maxroll ainda está confirmando onde ele dropa nesta Season.'}
    return {'k':'random','t':'Drop aleatório (qualquer monstro pode dropar). Também dá para fazer no Horadric Cube.'}

# ---------- itens ----------
TYPE_PT={'Helm':'Helm','ChestArmor':'Chest','Gloves':'Gloves','Legs':'Pants','Boots':'Boots','Amulet':'Amulet','Ring':'Ring','Charm':'Charm','Seal':'Seal'}
def slot_label(it):
    t=it.get('type','');n=(E['itemTypes'].get(t) or {}).get('name',t)
    return n
def item_info(x):
    k=x['id'];g=G['items'].get(k,{});e=E['items'].get(k,{})
    mt=g.get('magicType',0);name=e.get('name') or x.get('name') or k
    o={'n':name,'tipo':slot_label(g),'ico':ico(g.get('image'))}
    if 'Unique' in k or mt==2:
        o['r']='unique';aff=(g.get('explicits') or [None])[0]
        vals=None
        for ex in x.get('explicits',[]):
            if ex.get('uniquePriority')==0 or ex is x['explicits'][0]:
                vals=ex.get('values');break
        if aff and aff in E['affixes']:o['pw']=fmt(E['affixes'][aff].get('desc',''),vals)
        o['src']=source(name)
        if name in BL['myth']:o['r']='mythic'
    elif k.startswith('Talisman_Seal'):
        o['r']='seal';o['n']=x.get('name') or name
    elif g.get('type')=='Charm':
        o['r']='charm'
        st=g.get('set')
        if st:
            o['set']=(E['itemSets'].get(st) or {}).get('name',st)
            o['r']='set'
            o['setb']=[{'q':b['required'],'t':fmt((E['affixes'].get(b['affix']) or {}).get('desc',''))} for b in G['itemSets'].get(st,{}).get('bonuses',[])]
        else:o['n']=x.get('name') or name
    else:
        o['r']='legendary' if 'Legendary' in k else 'rare'
        o['n']=x.get('name') or name
    # aspect
    for a in x.get('aspects',[]) or []:
        key=next((kk for kk,v in G['affixes'].items() if v.get('id')==a.get('nid')),None)
        if key:
            ea=E['affixes'].get(key,{})
            nm=ASP.get(key) or ea.get('name') or ''
            o['asp']=nm;o['aspd']=fmt(ea.get('desc',''),a.get('values'))
    return o
AM=json.load(open(S+'d4/allmap.json'))
ASP={k:v for k,v in AM.items() if k.startswith('legendary_')}
AFF_BY_ID={}

# ---------- skills ----------
def skill_ico(power):
    s=G['skills'].get(power) or {}
    return ico((s.get('icons') or [0])[0])
def node_info(n):
    r=R.get(n.get('rewardId',''))
    if not r: return None
    p=r['power'];g=G['skills'].get(p,{});e=E['skills'].get(p,{})
    if 'mod' in r:
        mods=g.get('mods',[]);i=next((j for j,m in enumerate(mods) if m['id']==r['mod']),None)
        if i is not None:
            em=(e.get('mods') or [])
            nm=em[i]['name'] if i<len(em) else ''
            return {'n':nm,'of':e.get('name',''),'ico':ico(((mods[i].get('icons') or [0])[0]) or (g.get('icons') or [0])[0]),'max':r.get('ranks',1),'k':'mod'}
    return {'n':e.get('name',p),'ico':ico((g.get('icons') or [0])[0]),'max':r.get('ranks',1),'k':'skill' if r['type']==0 else 'passive'}

TREE_KEY={'Paladin':'Paladin_NEW'}
os.makedirs(OUT+'builds/d4/tree',exist_ok=True)
def write_tree(cls):
    T=G['skillTrees'][TREE_KEY.get(cls,cls)]
    xs=[n['pos']['x'] for n in T['nodes']];ys=[n['pos']['y'] for n in T['nodes']]
    nodes=[]
    for n in T['nodes']:
        o={'i':n['id'],'x':round(n['pos']['x']),'y':round(n['pos']['y'])}
        if n.get('root'):o['r']=n['root']
        if n.get('requiredLevel'):o['lv']=n['requiredLevel']
        nodes.append(o)
    ids={n['id']:k for k,n in enumerate(T['nodes'])}
    con=[]
    for c in T['connections']:
        a,b=c['node1'],c['node2']
        # node1/node2 são índices na lista de nós
        if a<len(T['nodes']) and b<len(T['nodes']):con.append([T['nodes'][a]['id'],T['nodes'][b]['id']])
    json.dump({'cls':cls,'box':[min(xs),min(ys),max(xs),max(ys)],'nodes':nodes,'con':con},open(OUT+f'builds/d4/tree/{cls}.json','w'),separators=(',',':'))
    return T

SLOT_ORDER=['4','5','13','14','15','18','16','17','6','7','8','9','10','11','12','20','21','22','23','24','25','26','27']
done_tree=set()
for f in sorted(glob.glob(OUT+'builds/d4/d4-*.json')):
    b=json.load(open(f));slug=b['src'].rstrip('/').split('/')[-1]
    dig=json.load(open(S+f'd4/dig/{slug}.json'))
    if not dig['pids']:print('sem perfil',f);continue
    raw=json.load(open(S+f"d4/raw/{dig['pids'][0]}.json"));data=json.loads(raw['data']) if isinstance(raw['data'],str) else raw['data']
    P=data['profiles']
    if b['tipo']=='endgame':cand=[p for p in P if p['name'] in('Endgame','Shadow Endgame')] or [p for p in P if 'Endgame' in p['name']]
    else:cand=[p for p in P if re.search('Leveling',p['name'])]
    pr=(cand or P)[0]
    cls=b['cls']
    T=write_tree(cls) if cls not in done_tree else G['skillTrees'][TREE_KEY.get(cls,cls)];done_tree.add(cls)
    # itens
    gear=[]
    items=data['items']
    for sl in sorted(pr['items'],key=lambda s:SLOT_ORDER.index(s) if s in SLOT_ORDER else 99):
        x=items.get(str(pr['items'][sl]))
        if not x:continue
        o=item_info(x);o.update(item_extra(x,x.get('id')))
        for _l,_i in o.get('sk',[]):
            if _i:need.add(int(_i.split('/')[-1].split('.')[0]))
        if o.get('myt') and o.get('r')=='unique':
            o['r']='mythic';o['src']=dict(o.get('src') or {'k':'mythic','t':''})
            o['src']['t']=('No perfil do guia, o autor usa este único já transformado em Mythic (Horadric Cube: versão Ancestral com 900 de Item Power + 5 Resplendent Sparks). '+o['src'].get('t','').split(' Também pode virar Mythic')[0]).strip()
        gear.append(o)
    # skill tree: lista de nós na ordem em que os pontos entram
    steps=(pr.get('skillTree') or {}).get('steps') or []
    seq=steps[-1]['data'] if steps else []
    byid={n['id']:n for n in T['nodes']}
    order=[];rank={}
    for nid in seq:
        rank[nid]=rank.get(nid,0)+1
        if order and order[-1][0]==nid:order[-1][1]+=1
        else:order.append([nid,1])
    tn={}
    for nid in rank:
        n=byid.get(nid)
        if not n:continue
        inf=node_info(n)
        if inf:tn[str(nid)]=inf
    tree={'cls':cls,'pts':len(seq),'rank':{str(k):v for k,v in rank.items()},'order':[o for o in order if str(o[0]) in tn],'info':tn}
    # barra
    barI={}
    for k in pr.get('skillBar',[]):
        nm=(E['skills'].get(k) or {}).get('name')
        if nm:barI[nm]=skill_ico(k)
    for x in b['bar']:
        if x['n'] in barI:x['ico']=barI[x['n']]
    # únicos destacados no texto: liga ao item do perfil
    gi={g['n']:g for g in gear}
    for u in b.get('uni',[]):
        g=gi.get(u['n'])
        if g:u.update({k:g[k] for k in('ico','pw','src','tipo','r','af','tp','sk','myt') if k in g})
        else:
            # único citado no guia mas fora deste perfil
            key=next((k for k,v in E['items'].items() if v.get('name')==u['n'] and 'Unique' in k),None)
            if key:
                gg=G['items'][key];u['ico']=ico(gg.get('image'));u['tipo']=slot_label(gg);u['src']=source(u['n'])
                aff=(gg.get('explicits') or [None])[0]
                if aff in E['affixes']:u['pw']=fmt(E['affixes'][aff].get('desc',''))
                u['r']='mythic' if u['n'] in BL['myth'] else 'unique'
    for a in b.get('asp',[]):
        g=next((g for g in gear if g.get('asp')==a['n']),None)
        if g:a['on']=g['tipo'];a['ico']=g['ico']
    b['gear']=gear;b['tree']=tree;b['prof']=pr['name']
    json.dump(b,open(f,'w'),ensure_ascii=False)
    print(os.path.basename(f),pr['name'],len(gear),'itens',tree['pts'],'pontos',len(tree['order']),'passos','bar',sum(1 for x in b['bar'] if 'ico' in x),'/',len(b['bar']))

# ---------- baixa os ícones ----------
D=OUT+'icons/d4i/';os.makedirs(D,exist_ok=True)
todo=[i for i in sorted(need) if not os.path.exists(D+f'{i}.webp')]
print('ícones',len(need),'novos',len(todo))
json.dump(sorted(need),open(S+'d4/icons_need.json','w'))

# ---------- ícones vazios (transparentes): usa o da skill de origem ----------
from PIL import Image
blank=set()
for i in need:
    p=D+f'{i}.webp'
    if os.path.exists(p):
        a=Image.open(p).convert('RGBA').getchannel('A')
        if a.getbbox() is None:blank.add(f'icons/d4i/{i}.webp')
for f in sorted(glob.glob(OUT+'builds/d4/d4-*.json')):
    b=json.load(open(f));ch=0
    if 'tree' not in b:continue
    sk={v['n']:v['ico'] for v in b['tree']['info'].values() if v['k']!='mod'}
    for v in b['tree']['info'].values():
        if v['ico'] in blank:
            pw=v.get('of');v['ico']=sk.get(pw,'') or next((x['ico'] for x in b['bar'] if x['n']==pw and x.get('ico')),'');ch+=1
    for g in b.get('gear',[]):
        if g.get('ico') in blank:g['ico']='';ch+=1
    if ch:json.dump(b,open(f,'w'),ensure_ascii=False);print('vazios corrigidos',os.path.basename(f),ch)
print('ícones vazios',len(blank))
