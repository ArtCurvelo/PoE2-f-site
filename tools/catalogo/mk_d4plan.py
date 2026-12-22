"""Dados do Planner do D4: árvores de skills, mercenários, War Plans, Paragon e glyphs (nomes PT/EN)."""
import json,re,os,subprocess,hashlib
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/760956131925/scratchpad/'
D=json.load(open(S+'d4img/data.min.json'));E=json.load(open(S+'d4img/data.enus.json'));P=json.load(open(S+'cat/d4ptbr.json'))
def gnum(f):
    try:return float(f)
    except:return None
def clean(t,val=None):
    t=t or ''
    t=re.sub(r'\{if:[^}]*\}.*?\{/if\}','',t,flags=re.S)
    def fm(m):
        body=m.group(1);fmt=m.group(2) or ''
        if val is not None and '{value' in body:
            v=val*100 if '*100' in body else val
            s=('%.1f'%v).rstrip('0').rstrip('.')
            return s+('%' if '%' in fmt else '')
        return '#'+('%' if '%' in fmt else '')
    t=re.sub(r'\[([^\[\]|]*)\|?([^\]|]*)\|?\]',fm,t)
    t=re.sub(r'\{icon:[^}]*\}','•',t)
    t=re.sub(r'\{/?[a-z_]+[^}]*\}','',t)
    t=re.sub(r'\r','',t);t=re.sub(r'\n{3,}','\n\n',t)
    t=t.replace('\\','')
    return t.strip()
def sk(pw,src):return (src['skills'].get(pw) or {})
ICONS={}
def ico(i):
    if not i:return -1
    if i not in ICONS:ICONS[i]=len(ICONS)
    return ICONS[i]
RW={}
def reward(rid):
    if rid in RW:return RW[rid]
    r=D['skillTreeRewards'].get(rid)
    if not r:return None
    pw=r.get('power');d=D['skills'].get(pw) or {};e=sk(pw,E);p=sk(pw,P)
    en=e.get('name','');pt=p.get('name','') or en;desc=clean(p.get('desc') or e.get('desc'))
    ic=(d.get('icons') or [0])[0]
    if r['type']==1 and r.get('mod'):
        mods=d.get('mods') or [];ix=next((i for i,m in enumerate(mods) if m.get('id')==r['mod']),-1)
        if ix>=0:
            me=(e.get('mods') or [{}]*99)[ix] if ix<len(e.get('mods') or []) else {}
            mp=(p.get('mods') or [{}]*99)[ix] if ix<len(p.get('mods') or []) else {}
            en=(me.get('name') or '')+' '+en if me.get('name') else en
            pt=(pt+' '+(mp.get('name') or me.get('name') or '')).strip() if (mp.get('name') or me.get('name')) else pt
            desc=clean(mp.get('desc') or me.get('desc')) or desc
            ic=(mods[ix].get('icons') or [ic])[0] or ic
    RW[rid]=len(RW);ROWS.append([r['type'],pt,en,r.get('ranks',1),ico(ic),desc[:900]])
    return RW[rid]
ROWS=[]
TR={}
for k,t in D['skillTrees'].items():
    nodes=[];idx={}
    for i,n in enumerate(t['nodes']):
        rid=n.get('rewardId');ri=reward(rid) if rid else None
        nodes.append([round(n['pos']['x']),round(n['pos']['y']),-1 if ri is None else ri,1 if n.get('root') else 0,n.get('requiredLevel',0),n.get('group',0)])
    conns=[[c['node1'],c['node2']] for c in t.get('connections',[])]
    TR[k]=[nodes,conns]
MER=[[k,E['mercenaries'][k]['name'],v['tree']] for k,v in D['mercenaries'].items()]
PW=P.get('warPlans',[])
WP=[[w['tree'],(PW[i-1].get('name') if 1<=i<=len(PW) and len(PW)==len(D['warPlans'])-2 else '') or E['warPlans'][i]['name'],E['warPlans'][i]['name'],ico(w['icon'])] for i,w in enumerate(D['warPlans'])]
# Paragon
AT=D['attributes'];AF=D['attributeFormulas']
def nodeText(code):
    n=D['paragonNodes'][code];lines=[]
    for a in n.get('attributes',[]):
        nm=(AT.get(str(a['id'])) or {}).get('name');f=AF.get(a.get('formula'),[{}])[0].get('formula');v=gnum(f) if f else None
        tp=P['attributeDescriptions'].get(nm) or E['attributeDescriptions'].get(nm)
        if tp:lines.append(clean(tp,v))
    return lines
NT=[];NIX={}
def nref(code):
    if code not in NIX:
        n=D['paragonNodes'].get(code) or {}
        e=(E['paragonNodes'].get(code) or {});p=(P['paragonNodes'].get(code) or {})
        nm=p.get('name') or e.get('name') or ''
        pw=n.get('power');desc=clean(p.get('desc') or e.get('desc') or (sk(pw,P).get('desc') if pw else '') or (sk(pw,E).get('desc') if pw else '') or '')
        kind='gate' if n.get('gate') or code=='Generic_Gate' else 'socket' if 'Socket' in code else 'start' if code.endswith('_Start') or 'StartNode' in code else ''
        NIX[code]=len(NT);NT.append([code,n.get('rarity',0),nm,desc or '\n'.join(nodeText(code)) if code in D['paragonNodes'] else '',e.get('name',''),kind])
    return NIX[code]
CLS={}
for c in D['classes'].values():
    B=[]
    for bk in c['paragonBoards']:
        b=D['paragonBoards'][bk];nm=(P['paragonBoards'].get(bk) or {}).get('name') or (E['paragonBoards'].get(bk) or {}).get('name') or bk
        B.append([bk,nm,(E['paragonBoards'].get(bk) or {}).get('name',''),b['width'],[nref(x) if x else -1 for x in b['nodes']]])
    CLS[c['name']]=B
CF=['Sorcerer','Druid','Barbarian','Rogue','Necromancer','Spiritborn','Paladin','Warlock']
GL=[]
for k,g in D['paragonGlyphs'].items():
    e=E['paragonGlyphs'].get(k) or {};p=P['paragonGlyphs'].get(k) or {}
    cl=[CF[i] for i,b in enumerate(g.get('classFilter') or []) if b and i<8]
    ic=[x for x in (g.get('icon') or []) if x]
    gd='\n'.join(clean((P['paragonGlyphAffixes'].get(a) or E['paragonGlyphAffixes'].get(a) or {}).get('desc','')) for a in g.get('affixes',[]) if (P['paragonGlyphAffixes'].get(a) or E['paragonGlyphAffixes'].get(a)))
    GL.append([k,p.get('name') or e.get('name') or k,e.get('name',''),','.join(cl),g.get('rarity',0),ico(ic[0] if ic else 0),gd[:700]])
OUT={'v':1,'rw':ROWS,'tr':TR,'mer':MER,'wp':WP,'nt':NT,'pb':CLS,'gl':GL}
json.dump(OUT,open(S+'d4plan/d4-plan.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(list(ICONS),open(S+'d4plan/icons.json','w'))
from PIL import Image
os.makedirs(S+'d4plan/img',exist_ok=True)
def dl(i):
    f=S+'d4plan/img/%d.webp'%i
    if not os.path.exists(f):subprocess.run(['curl','-s','-f','-o',f,'https://assets-ng.maxroll.gg/d4-tools/images/webp/%d.webp'%i])
    return f
L=list(ICONS)
with ThreadPoolExecutor(8) as ex:F=list(ex.map(dl,L))
T=48;C=24;import math
A=Image.new('RGBA',(C*T,math.ceil(len(F)/C)*T),(0,0,0,0));bad=0
for i,f in enumerate(F):
    try:im=Image.open(f).convert('RGBA')
    except Exception:bad+=1;continue
    im.thumbnail((T,T),Image.LANCZOS);A.paste(im,((i%C)*T+(T-im.width)//2,(i//C)*T+(T-im.height)//2),im)
A.save(S+'d4plan/d4-plan-0.webp','WEBP',quality=82,method=6)
OUT['ic']={'sh':'icons/cat/d4-plan-0.webp','t':T,'cols':C}
json.dump(OUT,open(S+'d4plan/d4-plan.json','w'),ensure_ascii=False,separators=(',',':'))
print('ícones sem arquivo',bad,'atlas KB',os.path.getsize(S+'d4plan/d4-plan-0.webp')//1024)
print('recompensas',len(ROWS),'árvores',len(TR),'nós paragon',len(NT),'glyphs',len(GL),'ícones',len(ICONS),'KB',os.path.getsize(S+'d4plan/d4-plan.json')//1024)
