"""Equipamento por fase das builds de PoE 1 a partir do PoB da Maxroll (XML já baixado)."""
import re, json, html, glob, os
POB='/tmp/claude-0/s/760956131925/scratchpad/p1/pob/'
BD='/home/user/cyclone-duelist-estudo/builds/poe1/'
SLOT={'Weapon 1':'w1','Weapon 2':'w2','Helmet':'hm','Body Armour':'bd','Gloves':'gl','Boots':'bo','Belt':'bt','Amulet':'am','Ring 1':'r1','Ring 2':'r2'}
RAR={'NORMAL':'normal','MAGIC':'magic','RARE':'rare','UNIQUE':'unique','RELIC':'unique'}
PH=[('Early Campaign','Começo da campanha'),('Late Campaign','Fim da campanha'),('Campaign','Campanha'),('Early Maps','Primeiros mapas'),('Early Mapping','Primeiros mapas'),('Mapping','Mapas'),('Early Endgame','Começo do endgame'),('Late Endgame','Fim do endgame'),('Endgame','Endgame'),('Act','Ato'),('Early Game','Começo'),('Midgame','Meio do jogo'),('Mid','Meio'),('Late','Fim'),('Early','Começo'),('Aspirational','Aspiracional'),('Level','Nível'),('example','exemplo'),('Wands','Varinhas'),('Big Staff','Cajado forte'),('ALTERNATIVE SETUP','Montagem alternativa'),('Stone','pedras'),('suppress','supressão'),('Leveling','Leveling'),('Swap','variante'),('Merc','Mercenário'),('Budget','econômico'),('Starter','inicial')]
def pht(t):
    t=re.sub(r'\s*\{[^}]*\}','',re.sub(r'\^x[0-9A-Fa-f]{6}|\^\d','',html.unescape(t))).strip()
    t=re.sub(r'(?<=[a-z])(?=[A-Z])',' ',t)
    o=t
    for a,b in PH: o=re.sub(r'\b'+a+r'\b',b,o)
    return o if o==t else f'{o} ({t})'
def rng(line,r):
    def f(m):
        a,b=float(m.group(1)),float(m.group(2));v=a+(b-a)*r
        return str(round(v,1)).rstrip('0').rstrip('.') if (a%1 or b%1) else str(int(round(v)))
    return re.sub(r'\((-?[\d.]+)-(-?[\d.]+)\)',f,line)
def parse(t):
    L=[html.unescape(l.strip()) for l in t.strip().split('\n') if l.strip() and not l.strip().startswith('<')]
    r=RAR.get(L[0].split(': ')[1],'rare');i=1
    name=L[i];i+=1;base=name
    if r in('rare','unique') and i<len(L) and ':' not in L[i]: base=L[i];i+=1
    props={};sel=None
    while i<len(L) and re.match(r'^[A-Za-z ]+: ',L[i]) and not L[i].startswith('{'):
        k,v=L[i].split(': ',1);props[k]=v;i+=1
        if k=='Implicits': break
    sel=props.get('Selected Variant')
    nimp=int(props.get('Implicits','0') or 0)
    mods=[];imp=[]
    for j,l in enumerate(L[i:]):
        vm=re.search(r'\{variant:([\d,]+)\}',l)
        if vm and sel and sel not in vm.group(1).split(','): continue
        rr=re.search(r'\{range:([\d.]+)\}',l);x=re.sub(r'\{[^}]*\}','',l).strip()
        x=rng(x,float(rr.group(1)) if rr else .5)
        if not x: continue
        (imp if j<nimp else mods).append(x)
    if name=='New Item' or r in('normal','magic'): name=base if r!='magic' else name
    o={'n':name,'r':r,'en':base}
    if r=='magic': o['en']=base
    if mods: o['mods']=mods
    if imp: o['imp']=imp
    req=props.get('LevelReq');
    if req: o['req']='Nível '+req
    if props.get('Sockets'): o['props']=['Engastes: '+props['Sockets']]
    if props.get('Quality'): o.setdefault('props',[]).append('Qualidade: '+props['Quality']+'%')
    return o
def magic_base(n):
    # nome mágico: "Prefixo Base of Sufixo" -> tenta achar a base nos ícones depois
    return n
def build(pid):
    x=open(POB+pid+'.xml').read()
    items={i:t for i,t in re.findall(r'<Item id="(\d+)"[^>]*>([\s\S]*?)</Item>',x)}
    fases=[]
    for a,body in re.findall(r'<ItemSet ([^>]*)>([\s\S]*?)</ItemSet>',x):
        A=dict(re.findall(r'(\w+)="([^"]*)"',a));sl={};sw1={};sw2={};ex=[]
        for s in re.findall(r'<Slot ([^>]*)/>',body):
            S=dict(re.findall(r'(\w+)="([^"]*)"',s));iid=S.get('itemId','0')
            if iid=='0' or iid not in items: continue
            n=S['name'];it=parse(items[iid])
            if n in('Weapon 1','Weapon 2'): sw1[SLOT[n]]=it
            elif n in('Weapon 1 Swap','Weapon 2 Swap'): sw2['w1' if n.startswith('Weapon 1') else 'w2']=it
            elif n in SLOT: sl[SLOT[n]]=it
            elif re.match(r'Flask \d$',n): ex.append(it)
        if not sl and not sw1: continue
        t=pht(A.get('title','') or 'Equipamento');t=re.sub(r'Endgame2','Endgame 2',t)
        fases.append({'t':t,'sets':[{'t':t,'slots':sl,'swap':[{'t':'Set 1','slots':sw1},{'t':'Set 2','slots':sw2},{'t':'Set 3','slots':{}}],'extra':ex}]})
    return fases
if __name__=='__main__':
    out={}
    for f in sorted(glob.glob(BD+'p1-*.json')):
        b=json.load(open(f));pid=b['planner'].rstrip('/').split('/')[-1]
        if not os.path.exists(POB+pid+'.xml'): print('sem xml',b['id'],pid);continue
        fs=build(pid);out[b['id']]=fs
        print(b['id'],len(fs),[ (x['t'],len(x['sets'][0]['slots']),len(x['sets'][0]['extra'])) for x in fs])
    json.dump(out,open('/tmp/claude-0/s/760956131925/scratchpad/p1eq.json','w'),ensure_ascii=False)
