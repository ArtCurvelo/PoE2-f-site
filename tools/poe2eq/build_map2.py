"""Dicionário EN -> {pt, img} a partir das listas do poe2db em português (pt/L_*.html)."""
import re,html,glob,json
K=lambda t:re.sub(r'[^a-z0-9]','',t.lower())
M={}
for f in sorted(glob.glob('L_*.html'))+['sup.html','sk.html']:
    s=open(f,encoding='utf-8').read()
    for m in re.finditer(r'<a [^>]*href="(?:/pt/)?([A-Z][^"#?/]*)"[^>]*>(.*?)</a>',s,flags=re.S):
        h,inner=m.group(1),m.group(2)
        e=M.setdefault(h,{})
        im=re.search(r'<img[^>]*src="(https://cdn\.poe2db\.tw/image/[^"]+)"',inner)
        if im and 'img' not in e:e['img']=im.group(1)
        un=re.search(r'<span class="uniqueName">(.*?)</span>',inner,flags=re.S)
        t=html.unescape(re.sub(r'<[^>]+>','',un.group(1) if un else inner)).strip()
        if t and len(t)<90 and 'pt' not in e:e['pt']=t
M={h:v for h,v in M.items() if v.get('pt')}
json.dump(M,open('map2.json','w'),ensure_ascii=False)
print(len(M),sum(1 for v in M.values() if 'img' in v))
for k in ['Rawhide_Belt','Leaden_Greathammer','Sadists_Mercy','Martial_Tempo','Martial_Tempo_I','Herald_of_Ash','Boneshatter','Chernobogs_Pillar','Ultimate_Life_Flask','Stone_Charm']:print(k,M.get(k))
