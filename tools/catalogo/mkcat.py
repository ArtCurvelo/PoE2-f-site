"""Catálogo unificado de itens dos 5 jogos: [en, pt, cat, r, img, sub, cls]
cat = espaço do boneco; r = raridade/tipo; sub = base/tipo legível; cls = restrição de classe."""
import json,re,html,collections
OUT={}
def clean(s):
    s=s or ''
    m=re.search(r'\[ms\]([^\[]*)',s)
    if m and re.search(r'\[(fs|fp|mp)\]',s):s=re.sub(r'\[(ms|fs|fp|mp)\][^\[]*',lambda x:'',s,count=0)+m.group(1) if False else re.sub(r'(\[(ms|fs|fp|mp)\][^\[]*)+',m.group(1),s)
    return re.sub(r'\[[a-z]+\]','',s).strip()
# ---------- PoE 2 / PoE 1 ----------
PCAT={'Amulets':'amuleto','Rings':'anel','Belts':'cinto','Boots':'botas','Gloves':'luvas','Helmets':'elmo','Body Armours':'armadura',
 'Bucklers':'offhand','Crest Shields':'offhand','Foci':'offhand','Quivers':'offhand','Targes':'offhand','Tower Shields':'offhand','Shields':'offhand',
 'Life Flasks':'frasco','Mana Flasks':'frasco','Hybrid Flasks':'frasco','Utility Flasks':'frasco','Tinctures':'frasco','Charms':'charm','Jewels':'joia','Abyss Jewels':'joia'}
WPN={'Bows','Crossbows','Daggers','One Hand Maces','One Hand Swords','One Hand Axes','Quarterstaves','Sceptres','Spears','Staves','Two Hand Maces','Two Hand Swords','Two Hand Axes','Wands','Claws','Rune Daggers','Thrusting One Hand Swords','Warstaves','Flails','Talismans','Traps'}
def pcat(c):return PCAT.get(c) or ('arma' if c in WPN else None)
for g,key in [('p2','poe2'),('p1','poe1')]:
    L=[]
    for x in json.load(open(f'{g}u.json')):
        c=pcat(x['cls'])
        if c:L.append([x['n'],x['pt'],c,'unique',x['img'],x['base']+(' / '+x['ptbase'] if x['ptbase'] and x['ptbase']!=x['base'] else ''),''])
    for x in json.load(open(f'{g}b.json')):
        c=pcat(x['cls'])
        if c:L.append([x['n'],x['pt'],c,'base',x['img'],x['cls'],''])
    OUT[key]=L
# ---------- D4 ----------
G=json.load(open('d4-tools.json'));E=json.load(open('/tmp/claude-0/s/760956131925/scratchpad/d4img/data.enus.json'));P=json.load(open('d4ptbr.json'))
DCAT={'Helm':'elmo','ChestArmor':'armadura','Gloves':'luvas','Legs':'calca','Boots':'botas','Amulet':'amuleto','Ring':'anel','Shield':'offhand','Focus':'offhand','FocusBookOffHand':'offhand','OffHandTotem':'offhand','Charm':'charm','HoradricSeal':'selo'}
DW={'Axe','Axe2H','Bow','Crossbow2H','Dagger','Flail','Glaive','Mace','Mace2H','Polearm','Quarterstaff','Scythe','Scythe2H','Staff','Sword','Sword2H','Wand'}
CLS=['Sorcerer','Barbarian','Druid','Rogue','Necromancer','Spiritborn','Paladin','Warlock']
def dcls(v):
    f=v.get('classFilter') or []
    on=[CLS[i] for i,b in enumerate(f) if b and i<len(CLS)]
    return '' if len(on) in (0,len(f)) or len(on)>=7 else ','.join(on)
L=[];seen=set()
for k,v in sorted(G['items'].items(),key=lambda kv:(0 if kv[1].get('magicType')==4 else 1,1 if re.match(r'^S\d+_',kv[0]) else 0)):
    t=v.get('type');c=DCAT.get(t) or ('arma' if t in DW else None)
    if not c or k.startswith(('QA','lewis','TEST','Runeword_','Talisman_Charm_Unique_')) or k.startswith('S10_') or re.match(r'^S\d+_.*_(Boots|Chest|Gloves|Helm|Legs)$',k) or 'test' in k.lower():continue
    mt=v.get('magicType');en=(E['items'].get(k) or {}).get('name','').strip();pt=clean((P['items'].get(k) or {}).get('name',''))
    if not en or not v.get('image') or re.search(r'\[ph|\(ph\)|not used|\(crucible\)|^test|grab bag|^boost |ugly bastard',en,re.I) or en in ('Helm','Charm','Gloves','Boots','Pants','Ring','Amulet'):continue
    if '_Unique_' in k or mt in (2,4):r='mythic' if mt==4 else 'unique'
    elif mt==3 and t=='Charm':r='set'
    elif t=='Charm' and 'Talisman' in k:r='charm'
    elif '_Normal_' in k and mt==0:r='base'
    elif t=='HoradricSeal':r='seal'
    else:continue
    kk=(en,c,'u' if r in('unique','mythic') else r)
    if kk in seen:continue
    img=next((i['male'] for i in v.get('images',[]) if i.get('male')),0) or v['image']
    seen.add(kk);L.append([en,pt,c,r,'https://assets-ng.maxroll.gg/d4-tools/images/webp/%d.webp'%img,t,dcls(v)])
for k,v in G['items'].items():
    if (k.startswith('Gem_') or k.startswith('Rune_')) and v.get('image'):
        en=(E['items'].get(k) or {}).get('name','').strip();pt=clean((P['items'].get(k) or {}).get('name',''))
        if en and (en,'x') not in seen:
            seen.add((en,'x'));L.append([en,pt,'gema' if k.startswith('Gem_') else 'runa','gem' if k.startswith('Gem_') else 'rune','https://assets-ng.maxroll.gg/d4-tools/images/webp/%d.webp'%v['image'],'Gem' if k.startswith('Gem_') else ('Rune of Ritual' if 'Condition' in k else 'Rune of Invocation'),''])
for k,v in G['affixes'].items():
    if not k.startswith('legendary_'):continue
    e=E['affixes'].get(k) or {};p=P['affixes'].get(k) or {}
    en=(e.get('prefix','').strip()+' Aspect' if e.get('prefix') else ('Aspect '+e.get('suffix','').strip() if e.get('suffix') else '')).strip()
    ptn=('Aspecto '+(p.get('prefix') or p.get('suffix') or '')).strip()
    if en and en!='Aspect' and ('asp',en) not in seen:
        seen.add(('asp',en));L.append([en,clean(ptn),'aspecto','aspect','','',dcls(v)])
L=[x for x in L if not (x[3]=='base' and x[0] in ('Axe','Dagger','Sword','Heavy Hammer'))]
OUT['d4']=L
# ---------- D2 ----------
R=json.load(open('d2raw.json'))
D2C=[('Amulets','amuleto'),('Rings','anel'),('Belts','cinto'),('Boots','botas'),('Gloves','luvas'),('Barb Helms','elmo'),('Pelts','elmo'),('Circlets','elmo'),('Helms','elmo'),('Body Armor','armadura'),
     ('Shrunken Heads','offhand'),('Grimoires','offhand'),('Targes','offhand'),('Shields','offhand'),('Charms','charm'),('Jewels','joia')]
def d2cat(s):
    for k,v in D2C:
        if s.startswith(k):return v
    return 'arma' if s and not s.startswith('Missing') else None
base_img={x['n']:x['img'] for x in R['base']}
L=[]
for kind,r in [('uniques','unique'),('sets','set'),('base','base')]:
    for x in R[kind]:
        c=d2cat(x['cat']) or (d2cat(next((b['cat'] for b in R['base'] if b['n']==x['base']),'')) if x['base'] else None)
        img=x['img'] or base_img.get(x['base'],'')
        if not c or not img:continue
        L.append([x['n'],'',c,r,'https://diablo2.io'+img,x['base'] if r!='base' else re.sub(r'\s+',' ',x['sub']).replace(' Base Item',''),''])
for x in R['runewords']:
    cats=x['cat'].replace('Missing v0.3 Data','').strip()
    c='armadura' if cats.startswith('Body Armor') else 'elmo' if cats.startswith('Helms') else 'offhand' if cats.startswith(('Shields','Paladin','Grimoires')) else 'arma'
    L.append([x['n'],'',c,'runeword','',cats,''])
OUT['d2']=L
# ---------- D3 (ícones depois) ----------
D=json.load(open('d3data.json'));T=json.load(open('d3pt.json'))['patch']
S3={'head':'elmo','shoulders':'ombros','neck':'amuleto','torso':'armadura','waist':'cinto','hands':'luvas','wrists':'bracadeiras','legs':'calca','feet':'botas','finger':'anel','onehand':'arma','twohand':'arma','offhand':'offhand','follower':'seguidor'}
L=[]
for i in D['items']:
    ty=D['itemTypes'].get(i['type'],{});c=S3.get(ty.get('slot'))
    if not c or i['quality'] not in ('legendary','set'):continue
    pt=clean((T['itemById'].get(i['id']) or {}).get('name',''))
    L.append([i['name'],pt,c,'set' if i['quality']=='set' else 'unique','d3:'+i['id'],ty.get('name',''),ty.get('class','')])
for k,v in D['legendaryGems'].items():
    L.append([v['name'],clean((T.get('legendaryGems',{}).get(k) or {}).get('name','')),'gema','gem','d3:'+v['id'],'Legendary Gem',''])
OUT['d3']=L
for g,L in OUT.items():
    print(g,len(L),collections.Counter((x[2]) for x in L).most_common(),collections.Counter(x[3] for x in L),'semPT',sum(1 for x in L if not x[1]))
json.dump(OUT,open('catraw.json','w'),ensure_ascii=False)
