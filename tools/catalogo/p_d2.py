import re,json,html,sys
def parse(f,kind):
    s=open(f,encoding='utf-8',errors='ignore').read()
    out=[]
    for a in s.split('<article class="element-item')[1:]:
        g=re.search(r'data-background-image="([^"]+_graphic[^"]*)"',a)
        n=re.search(r'<h3 class="z-sort-name"><a href="([^"]+)"[^>]*>([^<]+)</a>',a)
        if not n:continue
        cat=re.sub(r'\s+',' ',re.search(r'<span class="z-hidden">(.*?)</span>',a,re.S).group(1)).strip()
        cat=re.sub(r'<!--.*?-->','',cat).strip()
        sub=re.search(r'<h4[^>]*>\s*([^<]+)',a);sub=sub.group(1).strip() if sub else ''
        base=re.search(r'<a href="/base/[^"]*"[^>]*>([^<]+)</a>',a)
        out.append(dict(n=html.unescape(n.group(2).strip()),u=n.group(1),img=g.group(1) if g else '',cat=cat,sub=sub,base=html.unescape(base.group(1)) if base else ''))
    return out
R={k:parse(f'd2io_{k}.html',k) for k in ['uniques','sets','runewords','base']}
for k,v in R.items():
    print(k,len(v),sum(1 for x in v if x['img']));print('  ',v[0]);print('  ',v[-1])
    print('  cats',sorted(set(x['cat'] for x in v))[:40])
json.dump(R,open('d2raw.json','w'))
