"""Agrupa as runs do ranking do Pit (helltides.com/pit) por arquétipo e gera builds/d4/pit.json.
Entrada: byclass.json = {classe: [[tier, tempo, [skills]], ...]} extraído da página filtrada por classe."""
import json,sys,collections
SRC,OUT,DATE=sys.argv[1],sys.argv[2],sys.argv[3]
# (classe, skill que define o arquétipo, nome, id da build no site)
RULES={
 'barbarian':[('flay','Flay (Gritos)',None),('whirlwind','Whirlwind','d4-whirlwind-barbarian'),('leap','Leap e Call of the Ancients',None)],
 'sorcerer':[('meteor','Meteor e Inferno',None),('balllightning','Ball Lightning e Hydra','d4-ball-lightning-sorcerer')],
 'rogue':[('barrage','Barrage (Shadow Clone)',None),('puncture','Puncture e Rain of Arrows',None),('deathtrap','Death Trap',None),('flurry','Flurry e Dance of Knives','d4-flurry-rogue'),('danceofknives','Flurry e Dance of Knives','d4-flurry-rogue')],
 'druid':[('hurricane','Trample e Hurricane','d4-trample-druid'),('cataclysm','Cataclysm e Ravens',None),('poisoncreeper','Poison Creeper e companheiros',None),('lightningstorm','Trample e Hurricane','d4-trample-druid')],
 'necromancer':[('armyofthedead','Army of the Dead (lacaios)',None),('soulrift','Blood Lance',None),('bonespear','Bone Spear',None),('bonespirit','Bone Spirit','d4-bone-spirit-necromancer'),('sever','Sever e Bone Storm',None),('bonestorm','Lacaios e Bone Storm',None)],
 'spiritborn':[('rocksplitter','Rock Splitter (The Devourer)',None),('rushingclaw','Rushing Claw',None)],
 'paladin':[('blessedshield','Blessed Shield (Fortress)',None),('zenith','Zenith e Consecration',None)],
 'warlock':[('umbralchains','Umbral Chains (Vollach)',None),('bombardment','Bombardment e Dark Prison',None),('dreadclaws','Dread Claws','d4-dread-claws-warlock'),('blazingscream','Blazing Scream',None)],
}
PT={'barbarian':'Barbarian','sorcerer':'Sorcerer','rogue':'Rogue','druid':'Druid','necromancer':'Necromancer','spiritborn':'Spiritborn','paladin':'Paladin','warlock':'Warlock'}
def secs(t):m,s=t.split(':');return int(m)*60+int(s)
data=json.load(open(SRC));out={'fonte':'https://helltides.com/pit','data':DATE,'season':16,'classes':[]}
for c,rows in data.items():
    rows=[r for r in rows if r[2]]  # a 1ª linha é o destaque da Torre, sem skills
    g=collections.OrderedDict()
    for tier,tm,sk in rows:
        name=bid=None
        for key,n,b in RULES[c]:
            if key in sk:name,bid=n,b;break
        if not name:continue
        a=g.setdefault(name,{'n':name,'id':bid,'runs':0,'top':0,'low':999,'best':None})
        a['runs']+=1;a['low']=min(a['low'],tier)
        if tier>a['top'] or (tier==a['top'] and secs(tm)<secs(a['best'])):a['top'],a['best']=tier,tm
    arch=sorted(g.values(),key=lambda a:(-a['top'],secs(a['best']),-a['runs']))
    out['classes'].append({'cls':PT[c],'runs':len(rows),'top':max(r[0] for r in rows),'arch':arch})
out['classes'].sort(key=lambda c:(-c['top'],min(secs(a['best']) for a in c['arch'] if a['top']==c['top'])))
out['total']=sum(c['runs'] for c in out['classes'])
json.dump(out,open(OUT,'w'),ensure_ascii=False,indent=1)
for c in out['classes']:print(c['cls'],c['runs'],[(a['n'],a['top'],a['low'],a['runs'],a['best'],a['id']) for a in c['arch']])
