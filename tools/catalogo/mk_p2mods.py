"""Modificadores (afixos) do PoE 2 por tipo de item, em PT e EN, a partir das páginas do poe2db."""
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
KINDS=[('normal',''),('desecrated','D')]
for f in sorted(glob.glob(S+'p2mods/*_us.html')):
    page=os.path.basename(f)[:-8]
    if page in('mace','probe'):continue
    fp=f.replace('_us.html','_pt.html')
    try:U=mv(f);P=mv(fp)
    except Exception as e:continue
    ids=[]
    for kind,tag in KINDS:
        u=U.get(kind) or [];p=P.get(kind) or []
        if len(u)!=len(p):print('tamanho diferente',page,kind,len(u),len(p));p=[{}]*len(u) if not p else p
        fam=collections.OrderedDict()
        for a,b in zip(u,p):
            g=str(a.get('ModGenerationTypeID'));
            if g not in('1','2'):continue
            k=(tag,g,'|'.join(a.get('ModFamilyList') or []),re.sub(r'\(?[\d.]+(?:–[\d.]+)?\)?','#',txt(a.get('str'))))
            fam.setdefault(k,[]).append([int(a.get('Level') or 0),txt(b.get('str')) or txt(a.get('str')),txt(a.get('str'))])
        for k,T in fam.items():
            T.sort(key=lambda t:t[0])
            row=[int(k[1]),T[-1][1],T[-1][2],[[t[0],t[1]] for t in T],k[0]]
            key=json.dumps(row,ensure_ascii=False)
            if key not in MIX:MIX[key]=len(M);M.append(row)
            ids.append(MIX[key])
    PG[page]=ids
# bases de armadura -> página por atributo
AT={}
for fn in ['body','helmet','gloves','boots']:
    s=open(S+'pob2d/'+fn+'.lua').read()
    for m in re.finditer(r'name = "([^"]+)",.*?tags = \{([^}]*)\}',s,re.S):
        tags=re.findall(r'(\w+) = true',m.group(2))
        a=next((t[:-7] for t in tags if t.endswith('_armour') and t!='body_armour' and t.split('_')[0] in('str','dex','int')),None)
        if a:AT[m.group(1)]=a
CP={'Body Armours':'Body_Armours','Helmets':'Helmets','Gloves':'Gloves','Boots':'Boots'}
B=json.load(open(S+'cat/p2b.json'));BASE={}
for x in B:
    c=x['cls'];p=c.replace(' ','_')
    if c in CP:
        a=AT.get(x['n'])
        if a:
            q=CP[c]+'_'+a
            if q not in PG and a=='str_dex_int':q=CP[c]+'_str_dex'
            if q in PG:BASE[x['n']]=q
    elif p in PG:BASE[x['n']]=p
OUT={'v':1,'m':M,'pg':PG,'b':BASE}
json.dump(OUT,open(S+'p2mods/poe2-mods.json','w'),ensure_ascii=False,separators=(',',':'))
print('famílias',len(M),'páginas',len(PG),'bases ligadas',len(BASE),'de',len(B),'KB',os.path.getsize(S+'p2mods/poe2-mods.json')//1024)
