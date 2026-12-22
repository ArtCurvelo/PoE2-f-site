import re,html,json
RX=r'<a class="UniqueItems? UniqueItem" data-hover="[^"]*" href="([^"]*)"><img[^>]*src="([^"]+)"[^>]*></a></div><div class="flex-grow-1 ms-2"><div><a[^>]*><span class="uniqueName">([^<]+)</span>\s*<span class="uniqueTypeLine">([^<]*)</span></a></div><div>([^<]*)</div>'
def parse(f):
    s=open(f,encoding='utf-8').read()
    return [dict(id=m.group(1),img=m.group(2),n=html.unescape(m.group(3)),base=html.unescape(m.group(4)),cls=html.unescape(m.group(5))) for m in re.finditer(RX,s)]
for g in ['p2','p1']:
    us=parse(f'{g}u_us.html');pt=parse(f'{g}u_pt.html')
    print(g,len(us),len(pt))
    assert len(us)==len(pt) and all(a['img']==b['img'] for a,b in zip(us,pt))
    L,seen=[],set()
    for a,b in zip(us,pt):
        k=(a['n'],a['img'])
        if k in seen:continue
        seen.add(k);L.append(dict(a,pt=b['n'],ptbase=b['base'],ptcls=b['cls']))
    json.dump(L,open(f'{g}u.json','w'),ensure_ascii=False)
    print(' ',len(L),L[5])
