import re,html,json,sys,subprocess,os
D='/tmp/claude-0/s/760956131925/scratchpad/d4/'
def get(u,f):
    if not os.path.exists(f): subprocess.run(['curl','-s','-A','Mozilla/5.0',u,'-o',f])
    return open(f,encoding='utf-8',errors='replace').read()
def txt(s):
    t=re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>','',s)
    t=re.sub(r'<(br|/p|/li|/h\d|/div|/tr)[^>]*>','\n',t);t=re.sub(r'<li[^>]*>','\n- ',t);t=re.sub(r'<h(\d)[^>]*>',lambda m:'\n'+'#'*int(m.group(1))+' ',t)
    t=re.sub(r'<[^>]+>','',t);t=html.unescape(t)
    t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t);return t
for slug in sys.argv[1:]:
    s=get('https://maxroll.gg/d4/build-guides/'+slug,D+'raw/'+slug+'.html')
    M={}
    for a,b in re.findall(r'data-d4-id="([^"]*)"[^>]*?data-d4-text="([^"]*)"',s):M[a]=html.unescape(b)
    for a,b in re.findall(r'data-d4-text="([^"]*)"[^>]*?data-d4-id="([^"]*)"',s):M[b]=html.unescape(a)
    pids=sorted(set(re.findall(r'd4/planner/([a-z0-9]{8})',s)))
    t=txt(s);i=t.find('Written by');t=t[i:]
    j=t.find('# Changelog');t=t[:j] if j>0 else t
    upd=re.search(r'Updated\s*\n?\s*([A-Z][a-z]+ \d+, \d{4})',txt(s))
    title=re.search(r'<h1[^>]*>([\s\S]*?)</h1>',s)
    out={'slug':slug,'title':html.unescape(re.sub('<[^>]+>','',title.group(1))) if title else '','upd':upd.group(1) if upd else '','pids':pids,'map':M}
    prof=[]
    for pid in pids[:1]:
        pj=get('https://planners.maxroll.gg/profiles/d4/'+pid,D+'raw/'+pid+'.json')
        try:
            d=json.loads(pj);p=json.loads(d['data'])
            for pr in p['profiles']:
                its=[p['items'][str(v)]['id'] for v in pr['items'].values()]
                bd=pr['paragon']['steps'][-1]['data']['boards'] if pr.get('paragon',{}).get('steps') else []
                prof.append({'name':pr['name'],'level':pr.get('level'),'bar':[M.get(x,x) for x in pr['skillBar']],'items':[M.get(x,x) for x in its],'glyphs':[M.get(b.get('glyph'),b.get('glyph')) for b in bd],'boards':[b['id'] for b in bd]})
            out['author']=d.get('user',{}).get('username') if isinstance(d.get('user'),dict) else None
        except Exception as e: out['perr']=str(e)
    out['profiles']=prof
    json.dump(out,open(D+'dig/'+slug+'.json','w'),ensure_ascii=False,indent=0)
    open(D+'dig/'+slug+'.txt','w').write(t)
    print(slug,len(t),out['upd'],pids,[x['name'] for x in prof])
