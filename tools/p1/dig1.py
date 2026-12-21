import re,html,json,base64,zlib,subprocess,os,sys
SEL=sys.argv[1:]
scan={x['slug']:x for x in json.load(open('scan.json'))}
def txt(s):
    t=re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>','',s)
    t=re.sub(r'<(br|/p|/li|/h\d|/div|/tr)[^>]*>','\n',t);t=re.sub(r'<li[^>]*>','\n- ',t);t=re.sub(r'<h(\d)[^>]*>',lambda m:'\n'+'#'*int(m.group(1))+' ',t)
    t=re.sub(r'<[^>]+>','',t);t=html.unescape(t);t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t);return t
for slug in SEL:
    s=open('raw/'+slug+'.html',errors='replace').read();t=txt(s);i=t.find('Written by');t=t[i:]
    j=t.find('# Changelog');t=t[:j] if j>0 else t
    open('dig_'+slug+'.txt','w').write(t)
    pid=scan[slug]['pob'][0] if scan[slug]['pob'] else None
    info={}
    if pid:
        f='pob/'+pid+'.json'
        if not os.path.exists(f): subprocess.run(['curl','-s','-A','Mozilla/5.0','https://planners.maxroll.gg/profiles/poe/'+pid,'-o',f])
        d=json.load(open(f));code=json.loads(d['data'])['pobCode'];x=zlib.decompress(base64.urlsafe_b64decode(code+'='*(-len(code)%4))).decode()
        open('pob/'+pid+'.xml','w').write(x)
        b=re.search(r'<Build ([^>]*)>',x).group(1);A=dict(re.findall(r'(\w+)="([^"]*)"',b))
        sets=[]
        for m in re.finditer(r'<SkillSet id="(\d+)" title="([^"]*)">([\s\S]*?)</SkillSet>',x):
            gs=[]
            for sk in re.finditer(r'<Skill ([^>]*)>([\s\S]*?)</Skill>',m.group(3)):
                if 'enabled="false"' in sk.group(1): continue
                gems=[g for g,en in re.findall(r'nameSpec="([^"]*)"[^>]*?enabled="(\w+)"',sk.group(2)) if en=='true'] or re.findall(r'nameSpec="([^"]*)"',sk.group(2))
                if gems: gs.append(gems)
            sets.append([re.sub(r'\^\d','',html.unescape(m.group(2))),gs])
        info=dict(pid=pid,cls=A.get('className'),asc=A.get('ascendClassName'),bandit=A.get('bandit'),major=A.get('pantheonMajorGod'),minor=A.get('pantheonMinorGod'),sets=sets)
    json.dump(info,open('info_'+slug+'.json','w'))
    print('=====',slug,'|',info.get('cls'),info.get('asc'),info.get('bandit'),info.get('major'),info.get('minor'))
    for st,gs in info.get('sets',[]): print('  [',st,']',' / '.join('+'.join(g) for g in gs)[:260])
