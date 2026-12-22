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
PH=[(r'\(Crit\)$','(crítico)'),(r'^End Game$','Endgame'),(r'^Twister Leveling$','Leveling com Twister'),(r'^Campaign\b','Campanha'),(r'^Leveling\b','Leveling'),(r'^Mapping\b','Mapas'),(r'^Early Mapping\b','Começo dos mapas'),(r'^Early Maps\b','Começo dos mapas'),(r'^Maps\b','Mapas'),
    (r'^Early Game\b','Começo'),(r'^Midgame\b','Meio do jogo'),(r'^Aspirational\b','Aspiracional'),(r'^Apsirational\b','Aspiracional'),
    (r'^Alternative\b','Alternativa:'),(r'^Early Endgame\b','Começo do Endgame'),(r'^Late Endgame\b','Fim do Endgame'),(r'^Early Leveling\b','Começo do leveling'),
    (r'^Later Campaign\b','Fim da campanha'),(r'^Best in Slot\b','Melhor possível (BiS)'),(r'^Default$','Padrão'),(r'^Regular Setup$','Montagem padrão'),
    (r'^Alternative Slot Options, pick whichever$','Opções alternativas (escolha qualquer uma)'),(r'^Campaign Example$','Exemplo da campanha'),(r'^Lvl\b','Nível'),
    (r'^Interludes$','Interlúdios'),(r'^Min-Max$','Min-max'),(r'\(High Armour until then\)','(Armour alto até lá)'),(r'^ACT\b','Ato'),(r'^Act\b','Ato'),(r'\(Full screen\)','(tela cheia)'),(r'^Early Campaign$','Começo da campanha'),(r'^Late Campaign$','Fim da campanha'),(r'^Level\b','Nível'),(r' to Maps$',' até os mapas'),(r'\bStep\b','Etapa'),(r'& New Supports','e supports novos'),(r'\(Pick any 5l\)','(qualquer item com 5 links)'),(r'\(No ',"(sem "),(r'\(Ailith',"(com Ailith"),(r'^Lineage Supports$','Lineage Supports (suportes de linhagem)'),(r' & ',' e '),(r'^Early\b','Começo:'),(r'^Late\b','Fim:'),(r'^Mid\b','Meio:')]
PH.sort(key=lambda x:-len(x[0]))
def ptph(t):
    t=t.strip()
    for a,b in PH:t=re.sub(a,b,t)
    # nomes de itens dentro do título do set
    t=t.rstrip(':').strip()
    v=tr(t)
    return f'{v}' if v and v!=t else t
