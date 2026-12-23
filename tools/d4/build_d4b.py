import json,re,datetime,os,sys
sys.path.insert(0,os.path.dirname(__file__))
from txt_d4b import B
OUT='/home/user/cyclone-duelist-estudo/builds/d4/';os.makedirs(OUT,exist_ok=True)
AM=json.load(open('allmap.json'))
OV={'Spiritborn_Gorilla_Core':'Crushing Hand','Unrelenting Assault':'Crushing Hand','Barbarian_WarCry':'War Cry','Ferocity':'War Cry','Barbarian_GroundStomp':'Ground Stomp','Barbarian_Whirlwind':'Whirlwind','Barbarian_ChallengingShout':'Challenging Shout','Druid_VineCreeper':'Poison Creeper','Rogue_InvigoratingStrike':'Invigorating Strike','Necromancer_Sever':'Sever','Spiritborn_Eagle_Ultimate':'The Seeker','Warlock_DemonicSlash':None,'Warlock_Summon_Lunatic':None}
AUTH={'aoinomiku':'AoinoMiku','Mattias#8502':'Mattias','damn ':'damn'}
def sname(x):
    if x in OV: return OV[x]
    if x in AM: return AM[x]
    if '_' in x:
        p=x.split('_',1)[1];return re.sub(r'(?<=[a-z])(?=[A-Z])',' ',p) if '_' not in p else None
    return x
def mon(s):
    try: return datetime.datetime.strptime(s,'%B %d, %Y').strftime('%Y-%m-%d')
    except: return '2026-12-21'
idx=[]
for bid,b in B.items():
    d=json.load(open('dig/'+b['slug']+'.json'));t=open('dig/'+b['slug']+'.txt').read()
    P=d['profiles']
    if b['tipo']=='endgame': cand=[p for p in P if p['name'] in('Endgame','Shadow Endgame')] or [p for p in P if 'Endgame' in p['name']]
    else: cand=[p for p in P if re.search('Leveling',p['name'])] 
    pr=(cand or P)[0]
    bar=[];seen=set()
    for x in (b.get('bar') or pr['bar']):
        n=sname(x)
        if not n or n in seen: continue
        seen.add(n);bar.append({'n':n,'p':b['skills'].get(n,'')})
    for n,p in b['skills'].items():
        if n not in seen and b['tipo']=='leveling' and len(bar)<7: pass
    gl=[]
    m=re.search(r'Glyph [Ll]eveling [Pp]riority[^\n]*\n((?:- [^\n]*\n)+)',t)
    if m: gl=[re.sub(r'\s*'+re.escape(d['title'].split(' Build')[0])+'.*','',x[2:]).strip() for x in m.group(1).strip().split('\n')]
    gl=[re.split(r'\s{2,}| [A-Z][a-z]+ [A-Z][a-z]+ (Endgame|Paragon)',g)[0].strip() for g in gl if g]
    gl=[g.split(' ')[0] if len(g.split(' '))>3 else g for g in gl][:6]
    if not gl: gl=[g for g in pr['glyphs'] if g and '_' not in g]
    o=dict(id=bid,game='d4',t=b['t'],tp=b['tp'],cls=b['cls'],tipo=b['tipo'],sk=b['sk'],d=b['d'],
      author=AUTH.get(d.get('author'),d.get('author')),src='https://maxroll.gg/d4/build-guides/'+b['slug'],
      planner=('https://maxroll.gg/d4/planner/'+d['pids'][0]) if d['pids'] else '',
      upd=mon(d['upd']),season='Season 16 · Tyrael\'s Gambit',resumo=b['resumo'],fortes=b['fortes'],atencao=b['atencao'],dif=b['dif'],
      comecar=b.get('comecar',[]),fases=b.get('fases',[]),jogar=b['jogar'],bar=bar,
      uni=[{'n':k,'p':v} for k,v in b['uni'].items()],asp=[{'n':k,'p':v} for k,v in b['asp'].items()],
      glyphs=gl if b['tipo']=='endgame' else [],runas=b.get('runas',''),dicas=b.get('dicas',[]),par=b.get('par',''),ico='icons/d4c/'+b['cls'].lower()+'.webp')
    json.dump(o,open(OUT+bid+'.json','w'),ensure_ascii=False)
    idx.append({k:o[k] for k in('id','game','t','tp','cls','tipo','sk','d','author','src','upd','ico','par')})
    print(bid,pr['name'],[x['n'] for x in bar],gl)
old=json.load(open(OUT+'index.json'));ids={x['id'] for x in idx};json.dump([x for x in old if x['id'] not in ids]+idx,open(OUT+'index.json','w'),ensure_ascii=False,indent=0)
