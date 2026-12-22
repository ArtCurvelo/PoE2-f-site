import json,re,collections,os,subprocess,hashlib
G=json.load(open('d4-tools.json'));E=json.load(open('/tmp/claude-0/s/760956131925/scratchpad/d4img/data.enus.json'));P=json.load(open('d4ptbr.json'))
def clean(s):
    s=s or '';m=re.search(r'\[ms\]([^\[]*)',s)
    if m and re.search(r'\[(fs|fp|mp)\]',s):s=re.sub(r'(\[(ms|fs|fp|mp)\][^\[]*)+',m.group(1),s)
    return re.sub(r'\[[a-z]+\]','',s).strip()
CAT={'Basic':'Básica','Core':'Principal','Defensive':'Defensiva','Brawling':'Briga','Weapon Mastery':'Maestria com Armas','Ultimate':'Suprema'}
print(list(G['skillTrees']))
out=[];seen=set()
for cls,tr in G['skillTrees'].items():
    for n in tr['nodes']:
        r=G['skillTreeRewards'].get(n.get('rewardId') or '')
        if not r or r.get('type')!=0:continue
        k=r['power'];s=G['skills'].get(k)
        if not s:continue
        en=(E['skills'].get(k) or {}).get('name','');pt=clean((P['skills'].get(k) or {}).get('name',''))
        ic=(s.get('icons') or [0])[0]
        if not en or not ic or (cls,en) in seen:continue
        seen.add((cls,en));tag=(s.get('primaryTag') or '').replace('Skill_Primary_','')
        out.append([en,pt,cls,tag,'https://assets-ng.maxroll.gg/d4-tools/images/webp/%d.webp'%ic])
print(len(out),collections.Counter(x[2] for x in out),collections.Counter(x[3] for x in out))
print(out[:5])
json.dump(out,open('d4sk_raw.json','w'),ensure_ascii=False)
