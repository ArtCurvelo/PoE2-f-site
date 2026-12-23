"""Páginas estáticas para o Google (p/...), sitemap.xml e robots.txt. Rodar na raiz do site."""
import json,os,re,html,datetime
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
BASE='https://artcurvelo.github.io/PoE2-f-site/'
GN={'poe2':'Path of Exile 2','poe1':'Path of Exile','d4':'Diablo IV','d3':'Diablo III','d2':'Diablo II: Resurrected'}
GS={'poe2':'PoE 2','poe1':'PoE 1','d4':'D4','d3':'D3','d2':'D2'}
BI={'poe2':'builds/index.json','poe1':'builds/poe1/index.json','d4':'builds/d4/index.json','d3':'builds/d3/index.json','d2':'builds/d2/index.json'}
BF={'poe2':'builds/{}.json','poe1':'builds/poe1/{}.json','d4':'builds/d4/{}.json','d3':'builds/d3/{}.json','d2':'builds/d2/{}.json'}
E=lambda s:html.escape(str(s or ''),quote=True)
def strip(h):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',str(h or '')))).strip()
def short(t,n=155):
    t=strip(t);return t if len(t)<=n else t[:n-1].rsplit(' ',1)[0]+'…'
TODAY=datetime.date.today().isoformat()
CSS="""body{margin:0;background:#120d0c;color:#e9e2d6;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}main{max-width:820px;margin:0 auto;padding:24px 18px 60px}a{color:#f0b35a}h1{font-family:Georgia,serif;font-size:2rem;line-height:1.2;margin:.4em 0}h2{font-family:Georgia,serif;margin-top:1.6em;border-bottom:1px solid #3a2b26;padding-bottom:4px}.top{display:block;font-weight:700;font-size:1.05rem}.top img{width:28px;height:28px}.crumb{font-size:.85rem;opacity:.8}.cta{display:inline-block;background:#d8463f;color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:10px;margin:14px 0}.note{font-size:.85rem;opacity:.75;border-top:1px solid #3a2b26;margin-top:40px;padding-top:12px}ul.l{padding-left:20px}.tag{display:inline-block;border:1px solid #5a443b;border-radius:99px;padding:1px 10px;font-size:.8rem;margin:0 6px 6px 0}table{border-collapse:collapse;width:100%}td,th{border:1px solid #3a2b26;padding:6px;text-align:left;vertical-align:top}img{max-width:100%}"""
def page(path,title,desc,app_url,body,crumbs):
    depth=path.count('/');up='../'*depth
    canon=BASE+path
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Grimório"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}og.png"><meta property="og:locale" content="pt_BR"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{up}icons/site.svg"><style>{CSS}</style></head>
<body><main><a class="top" href="{up}" style="text-decoration:none;color:inherit">📖 Grimório <span style="font-weight:400;opacity:.7">· builds e manuais em português</span></a>
<p class="crumb">{' › '.join(crumbs)}</p>
{body}
<p><a class="cta" href="{up}{app_url}">Abrir no Grimório (versão completa e interativa)</a></p>
<p class="note">O Grimório é um site feito por fãs, sem fins lucrativos e sem anúncios. Não tem ligação com a Grinding Gear Games, com a Blizzard Entertainment, com o Maxroll, com o Mobalytics nem com os autores dos guias, que são sempre creditados. Path of Exile é marca da Grinding Gear Games. Diablo é marca da Blizzard Entertainment.</p>
</main></body></html>"""
URLS=[('',1.0)];HUB={}
def lst(x):
    if isinstance(x,list):return [strip(i if isinstance(i,str) else (i[0] if isinstance(i,list) and i else '')) for i in x if i]
    if isinstance(x,str) and x.strip():return [strip(x)]
    return []
for g in GN:
    idx=json.load(open(R+BI[g]));idx=idx if isinstance(idx,list) else idx.get('builds',[])
    if g=='poe2':
        idx=[{'id':'cyclone-duelist','t':'Cyclone Duelist','tp':'Ciclone · Duelista','cls':'Duelist','asc':'Master at Arms','tag':'League starter','ver':'1.0','author':'DEADRABB1T','src':'https://mobalytics.gg/poe-2/builds/cyclone-duelist-build-leveling-starter','d':'Cyclone e Charged Slash com o Duelista Master at Arms, do leveling ao endgame, com equipamento por fase, gemas, árvore de passivas e runas. Guia de DEADRABB1T (Mobalytics).'},
             {'id':'edc-infernalist','tag':'League starter','d':'Witch Infernalist com Essence Drain, Contagion e Dark Effigy: league starter do level 1 ao endgame. Guia de DEADRABB1T (Mobalytics).'}]+idx
    HUB[g]={'b':[],'m':[]}
    for b in idx:
        bid=b['id'];f=R+BF[g].format(bid)
        d=json.load(open(f)) if os.path.exists(f) else {}
        nm=b.get('tp') or d.get('tp') or b.get('t') or d.get('t');en=b.get('t') or d.get('t')
        title=f"{nm} – build de {GS[g]} em português | Grimório"
        desc=short(b.get('d') or d.get('resumo') or '')
        au=b.get('author') or d.get('author') or '';src=b.get('src') or d.get('src') or ''
        app=('#/build/'+bid) if g=='poe2' else f'#/jogo/{g}/build/{bid}'
        parts=[f"<h1>{E(nm)}</h1>",f"<p>{''.join(f'<span class=tag>{E(x)}</span>' for x in [GN[g],b.get('cls'),b.get('asc') or d.get('ascN'),b.get('tag') or b.get('tipo'),b.get('ver')] if x)}</p>"]
        if en and en!=nm:parts.append(f"<p>Nome original do guia: <b>{E(en)}</b></p>")
        parts+=[f'<p>{E(x)}</p>' for x in (lst(d.get('resumo')) or [strip(b.get('d'))])]
        for k,t in (('fortes','Pontos fortes'),('atencao','Pontos de atenção')):
            L=lst(d.get(k))
            if L:parts.append(f"<h2>{t}</h2><ul class=l>{''.join(f'<li>{E(x)}</li>' for x in L)}</ul>")
        L=lst(d.get('jogar')) if isinstance(d.get('jogar'),list) else []
        if L and all(len(x)<400 for x in L):parts.append(f"<h2>Como jogar</h2><ol>{''.join(f'<li>{E(x)}</li>' for x in L[:12])}</ol>")
        if au or src:parts.append(f"<h2>Crédito</h2><p>Guia original de <b>{E(au) or 'autor do guia'}</b>{f' — <a href=\"{E(src)}\" rel=\"nofollow noopener\">fonte</a>' if src else ''}. O Grimório traduz e organiza o guia em português, com os nomes oficiais do jogo.</p>")
        path=f'p/{g}/{bid}.html'
        os.makedirs(R+f'p/{g}',exist_ok=True)
        open(R+path,'w').write(page(path,title,desc or f'Build {nm} de {GN[g]} explicada em português.',app,'\n'.join(parts),[f'<a href="../../">Início</a>',f'<a href="./">{E(GN[g])}</a>','Build']))
        URLS.append((path,0.8));HUB[g]['b'].append((path,nm,desc))
    man=json.load(open(R+f'manuais/{g}.json'))
    for m in man.get('mans',[]):
        mid=m['id'];title=f"{strip(m.get('t'))} – manual de {GS[g]} em português | Grimório"
        desc=short(m.get('d') or '')
        app=('#/m/'+mid) if g=='poe2' else f'#/jogo/{g}/{mid}'
        body=[f"<h1>{E(strip(m.get('t')))}</h1><p><span class=tag>{E(GN[g])}</span><span class=tag>Manual</span></p><p>{E(strip(m.get('d')))}</p>"]
        for s in m.get('secs') or []:
            if isinstance(s,list) and len(s)>=2:
                h=re.sub(r'<(script|style|iframe)[^>]*>.*?</\1>','',str(s[1]),flags=re.S|re.I)
                h=re.sub(r'\son\w+="[^"]*"','',h);h=re.sub(r'<(button|input|select)[^>]*>.*?</\1>|<(input)[^>]*>','',h,flags=re.S|re.I)
                body.append(f"<h2>{E(strip(s[0]))}</h2>{h}")
        path=f'p/{g}/m-{mid}.html'
        open(R+path,'w').write(page(path,title,desc or f'Manual de {GN[g]} em português.',app,'\n'.join(body),[f'<a href="../../">Início</a>',f'<a href="./">{E(GN[g])}</a>','Manual']))
        URLS.append((path,0.7));HUB[g]['m'].append((path,strip(m.get('t')),desc))
    # página do jogo
    body=f"<h1>{E(GN[g])}: builds e manuais em português</h1><p>Guias traduzidos e organizados em português, com os nomes oficiais do jogo e crédito aos autores.</p>"
    body+="<h2>Manuais</h2><ul class=l>"+''.join(f'<li><a href="{os.path.basename(p)}">{E(t)}</a> — {E(d)}</li>' for p,t,d in HUB[g]['m'])+"</ul>"
    body+="<h2>Builds</h2><ul class=l>"+''.join(f'<li><a href="{os.path.basename(p)}">{E(t)}</a> — {E(d)}</li>' for p,t,d in HUB[g]['b'])+"</ul>"
    path=f'p/{g}/index.html'
    open(R+path,'w').write(page(path,f'{GN[g]} em português: builds e manuais | Grimório',f'Builds e manuais de {GN[g]} em português, com nomes oficiais e crédito aos autores. Site de fãs, sem fins lucrativos.',('' if g=='poe2' else f'#/jogo/{g}'),body,['<a href="../../">Início</a>',E(GN[g])]))
    URLS.append((f'p/{g}/',0.9))
body="<h1>Grimório: builds e manuais em português</h1><p>Builds e manuais de Path of Exile 2, Path of Exile, Diablo IV, Diablo III e Diablo II: Resurrected, em português, com os nomes oficiais dos jogos e crédito a quem fez cada guia.</p><ul class=l>"+''.join(f'<li><a href="{g}/">{E(GN[g])}</a> — {len(HUB[g]["b"])} builds e {len(HUB[g]["m"])} manuais</li>' for g in GN)+"</ul>"
open(R+'p/index.html','w').write(page('p/index.html','Todas as builds e manuais em português | Grimório','Lista de todas as builds e manuais do Grimório: Path of Exile 2, Path of Exile, Diablo IV, Diablo III e Diablo II, em português.','',body,['<a href="../">Início</a>','Tudo']))
URLS.append(('p/',0.9))
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for p,pr in URLS)+'</urlset>\n'
open(R+'sitemap.xml','w').write(sm)
open(R+'robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
print('páginas',len(URLS))
