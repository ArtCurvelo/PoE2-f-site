"""Texto de atributos (affixes) e têmperas dos itens do D4, a partir do data.min/data.enus do planner."""
import json,re
S='/tmp/claude-0/s/760956131925/scratchpad/'
G=json.load(open(S+'d4img/data.min.json'));E=json.load(open(S+'d4img/data.enus.json'));PT=json.load(open(S+'d4img/data.ptbr.json'))
ID={v.get('id'):k for k,v in G['affixes'].items() if isinstance(v,dict)}
AD=E['attributeDescriptions'];AT=G['attributes']
SKN={}
for k,v in E['skills'].items():
    if isinstance(v,dict) and v.get('name'):SKN[k]=v['name']
UI=E['uiStrings'];DT=UI.get('damageType',{});RT=UI.get('resourceType',{})
SKID={v['id']:k for k,v in G['skills'].items() if isinstance(v,dict) and 'id' in v}
def _djb(t):
    h=0
    for c in t.lower():h=(h*33+ord(c))&0xffffffff
    return h-(1<<32) if h>=1<<31 else h
TAGH={_djb(k):k for k in G.get('skillTags',{})}
def pname(nm,param,L=None):
    L=L or E;DT=L['uiStrings'].get('damageType',{});RT=L['uiStrings'].get('resourceType',{})
    try:pi=int(param)
    except Exception:pi=None
    if pi is not None and pi in TAGH and 'Tag' in nm:
        tg=(L.get('skillTags') or {}).get(TAGH[pi]) or E.get('skillTags',{}).get(TAGH[pi]) or {}
        if tg.get('name'):return clean(tg['name'])
    if pi is None:return re.sub(r'(?<=[a-z])(?=[A-Z])',' ',str(param).split('_')[-1])
    if 'Resource' in nm:return RT.get(str(pi))
    if re.search('Damage_Type|Resist|Element|Dot_Type|DOT|Bucketed',nm):return DT.get(str(pi))
    k=SKID.get(pi)
    if k:return clean((L['skills'].get(k) or E['skills'].get(k) or {}).get('name') or '') or None
    return None
def num(v):
    v=round(v,1);return str(int(v)) if v==int(v) else str(v)
def clean(s):
    s=s.replace('[fs]','').replace('[ms]','')
    s=re.sub(r'\|\d*([^:|;]*):([^;]*);',lambda m:m.group(2),s)
    s=re.sub(r'\{c_[a-z]+\}|\{/c\}|\{icon:[^}]*\}','',s);s=re.sub(r'\{/?[a-z_]+[^}]*\}','',s)
    return re.sub(r'\s+',' ',s).strip()
def attr_text(a,val,param=None,L=None):
    L=L or E;AD=L['attributeDescriptions']
    at=AT.get(str(a['id'])) or {};nm=at.get('name','')
    param=str(param) if param is not None else None
    key=nm+('#'+param if param else '')
    t=AD.get(key) or AD.get(nm)
    if not t:return ''
    def rep(m):
        expr,f=m.group(1),m.group(2)
        e=expr.replace('{value}',str(val)).replace('{value1}',str(val)).replace('{value2}',str(val))
        try:x=eval(e,{'__builtins__':{}})
        except Exception:return '#'
        return num(x)+('%' if '%' in f else '')
    t=re.sub(r'\[([^\]|]*)\|([^\]|]*)\|?[^\]]*\]',rep,t)
    if param is not None and '{value1}' in t:
        pn=pname(nm,param,L)
        if not pn:return ''
        t=t.replace('{value1}',pn)
    if '{value' in t:return ''
    return clean(t)
def affix_text(nid,values,L=None):
    k=ID.get(nid)
    if not k:return '',None
    g=G['affixes'][k];out=[]
    for i,a in enumerate(g.get('attributes',[])):
        v=(values or [0])[min(i,len(values or [0])-1)]
        t=attr_text(a,v,a.get('param'),L)
        if t:out.append(t)
    return ' · '.join(out),k
REC={};RECP={}
for i,r in enumerate(G['temperingRecipes']):
    en=(E['temperingRecipes'][i] or {}).get('name','') if i<len(E['temperingRecipes']) else ''
    pt=(PT['temperingRecipes'][i] or {}).get('name','') if i<len(PT['temperingRecipes']) else ''
    for tier in r.get('tiers',[]):
        for k in tier: REC.setdefault(k,en);RECP.setdefault(k,pt)
def iname(k,L):return clean(((L['items'].get(k) or {}).get('name')) or '')
def item_extra(x,own=None):
    """af: [pt,GA,en]; tp: [pt,GA,manual_pt,en,manual_en]; sk: ['PT (EN)']; myt: versão Mythic no perfil."""
    o={};af=[];tp=[]
    for e in x.get('explicits',[]) or []:
        t,k=affix_text(e['nid'],e.get('values'))
        if not t or k==own: continue
        tp_=affix_text(e['nid'],e.get('values'),PT)[0] or t
        af.append([tp_,1 if e.get('greater') else 0,t])
    for e in x.get('tempered',[]) or []:
        t,k=affix_text(e['nid'],e.get('values'))
        if t: tp.append([affix_text(e['nid'],e.get('values'),PT)[0] or t,1 if e.get('greater') else 0,RECP.get(k,''),t,REC.get(k,'')])
    sk=[]
    for k in x.get('sockets',[]) or []:
        en,pt=iname(k,E) or k,iname(k,PT)
        im=(G['items'].get(k) or {}).get('image')
        sk.append([f'{pt} ({en})' if pt and pt!=en else en,f'icons/d4i/{int(im)}.webp' if im else ''])
    if af:o['af']=af
    if tp:o['tp']=tp
    if sk:o['sk']=sk
    if x.get('mythic'):o['myt']=1
    return o
