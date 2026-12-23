import json,re,html,os,datetime,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from txt_p1b import B
OUT='/home/user/cyclone-duelist-estudo/builds/poe1/';os.makedirs(OUT,exist_ok=True)
scan={x['slug']:x for x in json.load(open('scan.json'))}
PANT={'TheBrineKing':'The Brine King','Lunaris':'Lunaris','Arakaali':'Arakaali','Solaris':'Solaris','Gruthkul':'Gruthkul','Garukhan':'Garukhan','Ralakesh':'Ralakesh','Abberath':'Abberath','Shakari':'Shakari','Tukohama':'Tukohama','Yugul':'Yugul','Ryslatha':'Ryslatha'}
def groups(blk):
    gs=[]
    for sk in re.finditer(r'<Skill ([^>]*)>([\s\S]*?)</Skill>',blk):
        if 'enabled="false"' in sk.group(1): continue
        gems=[]
        for gt in re.findall(r'<Gem ([^>]*)/?>',sk.group(2)):
            a=dict(re.findall(r'(\w+)="([^"]*)"',gt))
            if a.get('enabled','true')=='true' and a.get('nameSpec'): gems.append(html.unescape(a['nameSpec']))
        if gems: gs.append(gems)
    return gs
def mon(s):
    try: return datetime.datetime.strptime(s,'%B %d, %Y').strftime('%Y-%m-%d')
    except: return '2026-12-01'
idx=[]
for bid,b in B.items():
    sc=scan[b['slug']];pid=sc['pob'][0]
    x=open('pob/'+pid+'.xml').read()
    A=dict(re.findall(r'(\w+)="([^"]*)"',re.search(r'<Build ([^>]*)>',x).group(1)))
    sets=[]
    for m in re.finditer(r'<SkillSet id="(\d+)" title="([^"]*)">([\s\S]*?)</SkillSet>',x):
        g=groups(m.group(3))
        if g: sets.append({'t':re.sub(r'\s*\{[^}]*\}','',re.sub(r'\^\d','',html.unescape(m.group(2)))).strip() or 'Setup','g':g})
    if not sets:
        sk=re.search(r'<Skills[^>]*>([\s\S]*?)</Skills>',x)
        if sk: sets=[{'t':'Endgame','g':groups(sk.group(1))}]
    sets=sets[:8]
    for s in sets: s['g']=[g for g in s['g']][:9]
    cls=A.get('className');asc=A.get('ascendClassName')
    o=dict(id=bid,game='poe1',t=b['t'],tp=b['tp'],cls=cls,asc=asc,tipo='starter',d=b['d'],author=sc['au'],src='https://maxroll.gg/poe/build-guides/'+b['slug'],
      planner='https://maxroll.gg/poe/pob/'+pid,upd=mon(sc['upd']),season='3.30 · Covens of Umbra',resumo=b['resumo'],fortes=b['fortes'],atencao=b['atencao'],dif=b['dif'],
      comecar=[],fases=[],jogar=b['jogar'],bar=[],uni=[{'n':n,'p':p} for n,p in b.get('uni',[])],asp=[],glyphs=[],runas='',dicas=b.get('dicas',[]),par='',
      ascn=[{'n':n,'p':p} for n,p in b['asc']],gems=sets,bandit=('Matar os três (+1 ponto de passiva)' if A.get('bandit') in (None,'None','') else 'Ajudar '+A.get('bandit')),
      pant=[PANT.get(A.get('pantheonMajorGod'),A.get('pantheonMajorGod')),PANT.get(A.get('pantheonMinorGod'),A.get('pantheonMinorGod'))],ico='icons/p1a/'+asc.lower()+'.webp')
    o['pant']=[p for p in o['pant'] if p and p!='None']
    json.dump(o,open(OUT+bid+'.json','w'),ensure_ascii=False)
    idx.append({k:o[k] for k in('id','game','t','tp','cls','asc','tipo','d','author','src','upd','ico')})
    print(bid,cls,asc,len(sets),[s['t'] for s in sets],o['bandit'],o['pant'])
old=json.load(open(OUT+'index.json'));ids={x['id'] for x in idx};json.dump([x for x in old if x['id'] not in ids]+idx,open(OUT+'index.json','w'),ensure_ascii=False,indent=0)
