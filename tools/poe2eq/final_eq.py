"""Gera builds/eq/<id>.json (PoE2): todas as fases e sets, nome PT oficial + EN, ícones locais em icons/p2i/."""
import json,glob,os,re,subprocess,hashlib,concurrent.futures as cf
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
P=json.load(open(S+'mxr/eq/p2names.json'))
K=lambda t:re.sub(r'[^a-z0-9]','',(t or '').lower())
PK={K(k):v for k,v in P.items()}
def tr(n):
    v=P.get(n) or PK.get(K(n))
    return v['pt'] if v and v.get('pt') else None
def img(n):
    v=P.get(n) or PK.get(K(n));return v.get('img') if v else None
DL={}
def local(url):
    if not url:return ''
    m=re.search(r'/(?:Art|art)/(.+)\.(webp|png)$',url)
    nm=(re.sub(r'[^a-z0-9]+','_',m.group(1).lower()) if m else hashlib.md5(url.encode()).hexdigest()[:12])[-60:]+'.webp'
    DL[nm]=url;return 'icons/p2i/'+nm
PH=[(r'^Campaign\b','Campanha'),(r'^Leveling\b','Leveling'),(r'^Mapping\b','Mapas'),(r'^Early Mapping\b','Começo dos mapas'),(r'^Early Maps\b','Começo dos mapas'),(r'^Maps\b','Mapas'),
    (r'^Early Game\b','Começo'),(r'^Midgame\b','Meio do jogo'),(r'^Aspirational\b','Aspiracional'),(r'^Apsirational\b','Aspiracional'),
    (r'^Alternative\b','Alternativa:'),(r'^Early Endgame\b','Começo do Endgame'),(r'^Late Endgame\b','Fim do Endgame'),(r'^Early Leveling\b','Começo do leveling'),
    (r'^Later Campaign\b','Fim da campanha'),(r'^Best in Slot\b','Melhor possível (BiS)'),(r'^Default$','Padrão'),(r'^Regular Setup$','Montagem padrão'),
    (r'^Alternative Slot Options, pick whichever$','Opções alternativas (escolha qualquer uma)'),(r'^Campaign Example$','Exemplo da campanha'),(r'^Lvl\b','Nível'),
    (r'^Interludes$','Interlúdios'),(r'^Min-Max$','Min-max'),(r'\(High Armour until then\)','(Armour alto até lá)'),(r'^ACT\b','Ato'),(r'^Act\b','Ato'),(r'\(Full screen\)','(tela cheia)'),(r'^Early Campaign$','Começo da campanha'),(r'^Late Campaign$','Fim da campanha'),(r'^Level\b','Nível'),(r' to Maps$',' até os mapas'),(r'\bStep\b','Etapa'),(r'& New Supports','e supports novos'),(r'\(Pick any 5l\)','(qualquer item com 5 links)'),(r'\(No ',"(sem "),(r'\(Ailith',"(com Ailith"),(r'^Lineage Supports$','Lineage Supports (suportes de linhagem)'),(r' & ',' e '),(r'^Early\b','Começo:'),(r'^Late\b','Fim:'),(r'^Mid\b','Meio:')]
PH.sort(key=lambda x:-len(x[0]))
import phnames as _P;PH=_P.PH+[p for p in PH if p not in _P.PH]
PH.sort(key=lambda x:-len(x[0]))
def ptph(t):
    t=t.strip()
    for a,b in PH:t=re.sub(a,b,t)
    # nomes de itens dentro do título do set
    t=t.rstrip(':').strip()
    v=tr(t)
    return f'{v}' if v and v!=t else t
def item(x,mob=False):
    en=x['n'];pt=tr(en)
    o={'n':pt or en,'r':x['r']}
    if pt and pt!=en:o['en']=en
    if x.get('base') and x['base']!=en:
        bp=tr(x['base']);o['base']=(f"{bp} ({x['base']})" if bp and bp!=x['base'] else x['base'])
    u=img(en) or (img(x['base']) if x.get('base') else None) or (x.get('ico') if mob else None)
    o['ico']=local(u)
    if x.get('mods'):o['mods']=x['mods']
    for k in ('runes',):
        if x.get(k):o['mods']=o.get('mods',[])+['Runa: '+r for r in x[k]]
    if x.get('socks'):o['socks']=[(f'{tr(s)} ({s})' if tr(s) and tr(s)!=s else s) for s in x['socks']]
    if x.get('corr'):o['corr']=1
    if o['r']=='unique':o['src']={'k':'random','t':'Cai de qualquer monstro a partir do nível do item, sem chefe fixo. O jeito mais rápido é comprar no Trade.'}
    return o
for f in sorted(glob.glob(S+'mxr/eq/*.json')):
    if '/names' in f or 'cache' in f or 'p2names' in f:continue
    d=json.load(open(f));mob=d['src']=='mobalytics'
    out={'id':d['id'],'src':d['src'],'fases':[]}
    for ph in d['fases']:
        sets=[]
        for s in ph['sets']:
            sets.append({'t':ptph(s['t']),'slots':{k:item(v,mob) for k,v in s['slots'].items()},
              'swap':[{'t':w['t'],'slots':{k:item(v,mob) for k,v in w['slots'].items()}} for w in s.get('swap',[])],
              'extra':[item(v,mob) for v in s.get('extra',[])]})
        out['fases'].append({'t':ptph(ph['t']),'sets':sets})
    # ordem: no Mobalytics, "Late Endgame" vem primeiro; colocar no fim
    if mob:
        def rk(p):
            t=p['t'];m=re.search(r'Nível (\d+)',t) or re.search(r'Ato (\d+)',t)
            return (0,int(m.group(1))) if m else (1,0) if 'Começo do Endgame' in t else (3,0) if 'Fim do Endgame' in t else (2,0)
        out['fases'].sort(key=rk)
    json.dump(out,open(C+f'builds/eq/{d["id"]}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(d['id'],[p['t'] for p in out['fases']])
def get(kv):
    nm,url=kv;p=C+'icons/p2i/'+nm
    if os.path.exists(p):return 0
    r=subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',p+'.tmp',url])
    if r.returncode:return url
    subprocess.run(['python3','-c',f"from PIL import Image;im=Image.open('{p}.tmp');im.thumbnail((112,112));im.save('{p}','WEBP',quality=82)"]);os.remove(p+'.tmp');return 0
with cf.ThreadPoolExecutor(4) as ex:bad=[x for x in ex.map(get,DL.items()) if x]
print('icones',len(DL),'falhas',len(bad),bad[:5])
