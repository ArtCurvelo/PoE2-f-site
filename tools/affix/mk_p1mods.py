"""Modificadores (afixos) do PoE 1 por tipo de item, em PT e EN, a partir das páginas do poedb. Bases: Path of Building (PoE 1)."""
import json,re,html,glob,os,collections
S='/tmp/claude-0/s/760956131925/scratchpad/'
def mv(f):
    s=open(f).read();i=s.index('new ModsView(')+13;d=0
    for j in range(i,len(s)):
        c=s[j]
        if c=='{':d+=1
        elif c=='}':
            d-=1
            if not d:break
    return json.loads(s[i:j+1])
def txt(h):
    h=re.sub(r'<span class="ndash">[^<]*</span>','–',h or '');h=re.sub(r'<br\s*/?>','\n',h);h=re.sub(r'<[^>]+>','',h)
    return re.sub(r'[ \t]+',' ',html.unescape(h)).strip()
M=[];MIX={};PG={}
for f in sorted(glob.glob(S+'p1mods/*_us.html')):
    page=os.path.basename(f)[:-8]
    if page.startswith('base_') or page=='mods_index':continue
    fp=f.replace('_us.html','_pt.html')
    try:U=mv(f);P=mv(fp)
    except Exception as e:print('erro',page,e);continue
    u=U.get('normal') or [];p=P.get('normal') or []
    if len(u)!=len(p):print('tamanho diferente',page,len(u),len(p));p=[{}]*len(u)
    fam=collections.OrderedDict()
    for a,b in zip(u,p):
        g=str(a.get('ModGenerationTypeID'))
        if g not in('1','2'):continue
        k=(g,'|'.join(a.get('ModFamilyList') or []),re.sub(r'\(?[\d.]+(?:–[\d.]+)?\)?','#',txt(a.get('str'))))
        fam.setdefault(k,[]).append([int(a.get('Level') or 0),txt(b.get('str')) or txt(a.get('str')),txt(a.get('str'))])
    ids=[]
    for k,T in fam.items():
        T.sort(key=lambda t:t[0])
        row=[int(k[0]),T[-1][1],T[-1][2],[[t[0],t[1]] for t in T],'']
        key=json.dumps(row,ensure_ascii=False)
        if key not in MIX:MIX[key]=len(M);M.append(row)
        ids.append(MIX[key])
    PG[page]=ids
TP={'Amulet':'Amulets','Belt':'Belts','Bow':'Bows','Claw':'Claws','Dagger':'Daggers','Ring':'Rings','Quiver':'Quivers','Sceptre':'Sceptres','Staff':'Staves','Wand':'Wands',
    'One Handed Axe':'One_Hand_Axes','One Handed Mace':'One_Hand_Maces','One Handed Sword':'One_Hand_Swords','Two Handed Axe':'Two_Hand_Axes','Two Handed Mace':'Two_Hand_Maces','Two Handed Sword':'Two_Hand_Swords',
    'Body Armour':'Body_Armours','Helmet':'Helmets','Gloves':'Gloves','Boots':'Boots','Shield':'Shields'}
BASE={}
for f in glob.glob(S+'pob1d/*.lua'):
    s=open(f).read()
    for m in re.finditer(r'itemBases\["([^"]+)"\] = \{(.*?)\n\}',s,re.S):
        n,b=m.group(1),m.group(2);t=re.search(r'type = "([^"]+)"',b);st=re.search(r'subType = "([^"]+)"',b)
        t=t.group(1) if t else '';st=st.group(1) if st else ''
        tags=re.findall(r'(\w+) = true',re.search(r'tags = \{([^}]*)\}',b).group(1)) if 'tags = {' in b else []
        q=None
        if t=='Flask':q={'Life':'Life_Flasks','Mana':'Mana_Flasks','Hybrid':'Life_Flasks'}.get(st,'Utility_Flasks')
        elif t=='Jewel':q={'Crimson Jewel':'Crimson_Jewel','Viridian Jewel':'Viridian_Jewel','Cobalt Jewel':'Cobalt_Jewel','Prismatic Jewel':'Prismatic_Jewel'}.get(n)
        elif t=='Dagger' and 'rune_dagger' in tags:q='Rune_Daggers'
        elif t=='Staff' and 'warstaff' in tags:q='Warstaves'
        elif t=='One Handed Sword' and ('rapier' in tags or st=='Thrusting'):q='Thrusting_One_Hand_Swords'
        elif t in('Body Armour','Helmet','Gloves','Boots','Shield'):
            a=next((x[:-7] for x in tags if x.endswith('_armour') and x.split('_')[0] in('str','dex','int')),None)
            if t=='Shield':a=next((x[:-7] for x in tags if x.endswith('_shield') and x.split('_')[0] in('str','dex','int')),a)
            if a:
                q=TP[t]+'_'+a
                if q not in PG and a=='str_dex_int':q=TP[t]+'_str_dex'
        else:q=TP.get(t)
        if q in PG:BASE[n]=q
OUT={'v':1,'m':M,'pg':PG,'b':BASE}
o='/home/user/cyclone-duelist-estudo/items/poe1-mods.json'
json.dump(OUT,open(o,'w'),ensure_ascii=False,separators=(',',':'))
print('famílias',len(M),'páginas',len(PG),'bases ligadas',len(BASE),'KB',os.path.getsize(o)//1024)
miss=collections.Counter()
for f in glob.glob(S+'pob1d/*.lua'):
    for n in re.findall(r'itemBases\["([^"]+)"\]',open(f).read()):
        if n not in BASE:miss[os.path.basename(f)]+=1
print('bases sem página',dict(miss))
