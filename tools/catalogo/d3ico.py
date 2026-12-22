import json,os,subprocess,re
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('d3data.json'))
B='https://assets.diablo3.blizzard.com/d3/icons/'
CL=['demonhunter','barbarian','crusader','monk','necromancer','witchdoctor','wizard']
def get(cands,f):
    if os.path.exists(f) and os.path.getsize(f)>200:return True
    for u in cands:
        r=subprocess.run(['curl','-s','-f','-o',f,u])
        if r.returncode==0 and os.path.getsize(f)>200:return True
    if os.path.exists(f):os.remove(f)
    return False
jobs={}
for i in D['items']:
    ty=D['itemTypes'].get(i['type'],{});c=ty.get('class') or D.get('itemPowerClasses',{}).get((i.get('required',{}).get('custom') or {}).get('id',''))
    order=([c] if c in CL else [])+[x for x in CL if x!=c]
    k=i['id'].lower();jobs['d3:'+i['id']]=[f'{B}items/large/{k}_{cl}_{g}.png' for cl in order[:3] for g in ('male','female')]+[f'{B}items/large/{k}.png']
for k,v in D['legendaryGems'].items():
    jobs['d3:'+v['id']]=[f'{B}items/large/{v["id"].lower()}_demonhunter_male.png']
for cls,SK in D['skills'].items():
    if cls=='attack':continue
    for k,v in SK.items():jobs[f'd3s:{cls}:{v["id"]}']=[f'{B}skills/64/{p}{cls}_{n}{sf}.png' for n in dict.fromkeys([k,v["id"].replace("-","")]) for p in ('','x1_','p6_','p2_') for sf in ('','_v2')]
    for k,v in D['passives'][cls].items():jobs[f'd3p:{cls}:{v["id"]}']=[f'{B}skills/64/{p}{cls}_passive_{n}{sf}.png' for n in dict.fromkeys([k,v["id"].replace("-","")]) for p in ('','x1_','p6_','p2_') for sf in ('','_v2')]
def run(kv):
    k,c=kv;f='d3img/'+re.sub(r'[^a-zA-Z0-9_]','_',k)+'.png';return k,(f if get(c,f) else None)
with ThreadPoolExecutor(6) as ex:R=dict(ex.map(run,jobs.items()))
json.dump(R,open('d3ico.json','w'))
miss=[k for k,v in R.items() if not v];print(len(R),'faltando',len(miss),miss[:15])
