"""Equipamento completo das builds do Mobalytics (HTML enviado pelo usuário). Saída: mxr/eq/<id>.json"""
import json,re,glob,sys,html as H
S='/tmp/claude-0/s/760956131925/scratchpad/'
def state(f):
    s=open(f,encoding='utf-8').read();i=s.index('window.__PRELOADED_STATE__');j=s.index('=',i)+1;k=s.index('</script>',j)
    return json.loads(s[j:k].strip().rstrip(';'))
SL={'mainHand':'w1','offHand':'w2','helmet':'hm','body':'bd','gloves':'gl','boots':'bo','belt':'bt','amulet':'am','leftRing':'r1','rightRing':'r2'}
EX=['flask1','flask2','charm1','charm2','charm3','charm4','charm5','charm6','extraRing']
names=set()
def conv(x):
    if not x:return None
    c=x.get('commonItem') or x.get('uniqueItem') or (x if 'name' in x else None)
    if not c or not c.get('name'):return None
    u=bool(c.get('isUnique'))
    o={'n':c['name'],'r':'unique' if u else 'rare','ico':c.get('iconURL',''),'mods':[m['description'] for m in (c.get('explicitDescriptions') or [])][:12]}
    if c.get('modifiers') and 'Corrupted' in c['modifiers']:o['corr']=1
    names.add(c['name']);return o
def run(f,bid):
    d=state(f);V=[];TT={}
    def walk(o):
        if isinstance(o,dict):
            if 'buildVariants' in o and not V:V.append(o['buildVariants'])
            if 'title' in o and 'id' in o and isinstance(o.get('title'),str) and 'childrenIds' in o:TT[o['id']]=o['title']
            for v in o.values():walk(v)
        elif isinstance(o,list):
            for v in o:walk(v)
    walk(d)
    ph=[]
    for v in V[0]['values']:
        t=TT.get(v['id'])
        if not t:continue
        eq=v.get('equipment') or {};slots={}
        if not eq:continue
        for k,s in SL.items():
            if k in('mainHand','offHand'):continue
            c=conv(eq.get(k))
            if c:slots[s]=c
        swap=[]
        for n in (1,2,3):
            w={}
            for k,s in (('mainHand','w1'),('offHand','w2')):
                c=conv((eq.get(k) or {}).get('set%d'%n))
                if c:w[s]=c
            if w:swap.append({'t':'Set %d'%n,'slots':w})
        extra=[c for c in (conv(eq.get(k)) for k in EX) if c]
        ph.append({'t':t,'sets':[{'t':'Equipamento','slots':slots,'swap':swap,'extra':extra}]})
    json.dump({'id':bid,'src':'mobalytics','fases':ph},open(S+f'mxr/eq/{bid}.json','w'),ensure_ascii=False)
    print(bid,[(p['t'],len(p['sets'][0]['slots']),[s['t'] for s in p['sets'][0]['swap']],len(p['sets'][0]['extra'])) for p in ph])
U='/root/.claude/uploads/43088f6d-5b38-54a2-831e-9bcbfdba7118/'
run(glob.glob(U+'7fdef9fe-*.html')[0],'cyclone-duelist')
run(glob.glob(U+'c875de35-*.html')[0],'edc-infernalist')
json.dump(sorted(names),open(S+'mxr/eq/names_mob.json','w'),ensure_ascii=False)
