import re,html,json,subprocess,time,os,sys
HOST={'p2':'https://poe2db.tw','p1':'https://poedb.tw'}
SKIP={'Maps','Contracts','Pieces','Fishing Rods','Tablet','Idols','Relics','Blueprints'}
RX=r'<a class="whiteitem ([^"]*)" data-hover="[^"]*" href="([^"]+)"><img[^>]*src="([^"]+)"[^>]*></a></div><div class="flex-grow-1 ms-2"><a[^>]*>([^<]+)</a>(.{0,3000}?)(?=<div class="col">|$)' 
def get(g,lang,page):
    f=f'bp/{g}_{lang}_{page}.html'
    if not os.path.exists(f) or os.path.getsize(f)<2000:
        subprocess.run(['curl','-sL','-A','Mozilla/5.0','-o',f,f'{HOST[g]}/{lang}/{page}']);time.sleep(0.4)
    return open(f,encoding='utf-8',errors='ignore').read()
for g in ['p2','p1']:
    U=json.load(open(f'{g}u.json'))
    classes=sorted(set(x['cls'] for x in U)-SKIP)
    if g=='p2':classes+=['Spears','Flails','Traps']
    out=[];seen=set()
    for c in classes:
        page=c.replace(' ','_')
        us=get(g,'us',page);pt=get(g,'pt',page)
        A=list(re.finditer(RX,us,re.S));B=list(re.finditer(RX,pt,re.S))
        bp={m.group(2):m for m in B}
        n=0
        for m in A:
            href=m.group(2)
            if href in seen:continue
            seen.add(href);n+=1
            lv=re.search(r'Level\D{0,40}?(\d+)',re.sub('<[^>]+>',' ',m.group(5)))
            b=bp.get(href)
            out.append(dict(id=href,img=m.group(3),n=html.unescape(m.group(4)).strip(),pt=html.unescape(b.group(4)).strip() if b else '',cls=c,lv=int(lv.group(1)) if lv else 0))
        # itens cujo bloco foge do padrão: nome pelo href, PT pelo texto do link na página PT
        for m in re.finditer(r'<a class="whiteitem [^"]*" data-hover="[^"]*" href="([^"/]+)"><img[^>]*src="([^"]+)"',us):
            href=m.group(1)
            if href in seen:continue
            seen.add(href);n+=1
            mp=re.search(r'href="'+re.escape(href)+r'">([^<]+)</a>',pt)
            out.append(dict(id=href,img=m.group(2),n=href.replace('_',' '),pt=html.unescape(mp.group(1)).strip() if mp else '',cls=c,lv=0))
        print(g,c,len(A),len(B),n,file=sys.stderr)
    json.dump(out,open(f'{g}b.json','w'),ensure_ascii=False);print(g,len(out),sum(1 for x in out if x['pt']))
