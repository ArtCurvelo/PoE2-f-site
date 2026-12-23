"""Runas nas builds PoE2 que vieram do Mobalytics (Ciclone e EDC): item.sk"""
import json,re,collections
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
M=json.load(open(S+'rn/map.json'))
SL=lambda t:re.sub(r'[^a-z0-9]+','-',t.lower().replace("'",'')).strip('-')
BY={SL(v['en']):v for v in M.values()}
def lab(slug):
    v=BY.get(slug)
    if not v:return [slug.replace('-',' ').title(),'']
    pt=v.get('pt');en=v['en']
    return [f'{pt} ({en})' if pt and pt!=en else en,'icons/p2r/'+v['href'].lower()+'.webp' if v.get('img') else '']
def state(f):
    s=open(f,encoding='utf-8').read()
    if s.lstrip().startswith('{'):return json.loads(s)
    i=s.index('window.__PRELOADED_STATE__');j=s.index('=',i)+1;k=s.index('</script>',j);return json.loads(s[j:k].strip().rstrip(';'))
USED=set(json.load(open(S+'rn/used.json')))
for bid,sf,out in (('cyclone-duelist',S+'mob/cyc_state.json',C+'builds/eq/cyclone-duelist.json'),('edc-infernalist',S+'edc/state.json',C+'builds/edc-infernalist.json')):
    st=state(sf);K={};unk=set()
    def walk(o):
        if isinstance(o,dict):
            if o.get('runes') and isinstance(o['runes'],list):
                c=o.get('commonItem') or o.get('uniqueItem') or {}
                if c.get('name'):
                    L=[lab(r.get('slug','')) for r in o['runes'] if isinstance(r,dict)]
                    [unk.add(r['slug']) for r in o['runes'] if isinstance(r,dict) and r.get('slug') not in BY]
                    mods=tuple([m['description'] for m in (c.get('explicitDescriptions') or [])][:12])
                    K.setdefault((c['name'],mods),L);K.setdefault((c['name'],None),L)
            for v in o.values():walk(v)
        elif isinstance(o,list):
            for v in o:walk(v)
    walk(st)
    d=json.load(open(out));n=[0,0]
    def put(o):
        if isinstance(o,dict):
            if isinstance(o.get('n'),str) and 'r' in o:
                nm=o.get('en') or o['n'];L=K.get((nm,tuple(o.get('mods') or []))) or K.get((nm,None))
                if L:o['sk']=L;n[0]+=1;[USED.add(l[1]) for l in L if l[1]]
                else:n[1]+=1
                return
            for v in o.values():put(v)
        elif isinstance(o,list):
            for v in o:put(v)
    put(d.get('eq',d) if bid=='edc-infernalist' else d)
    json.dump(d,open(out,'w'),ensure_ascii=False,separators=(',',':'))
    print(bid,'chaves',len(K),'com runa',n[0],'sem',n[1],'slugs desconhecidos',unk)
json.dump(sorted(USED),open(S+'rn/used.json','w'))
