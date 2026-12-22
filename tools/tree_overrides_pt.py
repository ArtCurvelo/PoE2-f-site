"""Tradução PT dos nós por classe (tree-data.json 'ov'): 1) modelo EN->PT dos nós já traduzidos (pt-tree.json),
2) página do poe2db em PT (og:title/og:description), aceita só se os números baterem."""
import json,re,os,subprocess,time,html
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
D=json.load(open(C+'tree-data.json'));P=json.load(open(C+'pt-tree.json'))
NUM=re.compile(r'\d+(?:\.\d+)?')
tpl=lambda s:NUM.sub('#',s)
NM={};ST={}
for n in D['nodes']:
    p=P.get(str(n[0]))
    if not p or not n[4]:continue
    NM.setdefault(n[4][0],p[0])
    if len(n[4][1])==len(p[1]):
        for a,b in zip(n[4][1],p[1]):
            if NUM.findall(a)==NUM.findall(b):ST.setdefault(tpl(a),tpl(b))
def fill(t,nums):
    it=iter(nums);return re.sub('#',lambda m:next(it,'#'),t)
def page(en):
    f=S+'ptpas/'+re.sub(r'[^A-Za-z0-9_-]','',en.replace(' ','_'))+'.html'
    if not os.path.exists(f):
        subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',f,'https://poe2db.tw/pt/'+en.replace(' ','_')]);time.sleep(.3)
    if not os.path.exists(f):return None
    s=open(f,errors='ignore').read()
    t=re.search(r'og:title" content="([^"]*)"',s);d=re.search(r'og:description" content="([^"]*)"',s)
    if not t:return None
    return html.unescape(t.group(1)).strip(),[x.strip() for x in html.unescape(d.group(1)).split('\n') if x.strip()] if d else []
ok=0;tot=0;left=[]
for c,m in D['ov'].items():
    for k,v in m.items():
        nm,st,ix=v[:3];tot+=1
        ptn=NM.get(nm);pts=[]
        for s in st:
            t=ST.get(tpl(s));pts.append(fill(t,NUM.findall(s)) if t else None)
        if ptn is None or None in pts:
            pg=page(nm)
            if pg and len(pg[1])==len(st) and all(NUM.findall(a)==NUM.findall(b) for a,b in zip(st,pg[1])):
                ptn=ptn or pg[0];pts=[p or q for p,q in zip(pts,pg[1])]
            elif pg and ptn is None and pg[0]:
                ptn=None
        if ptn and None not in pts:ok+=1
        else:left.append((c,nm,[s for s,p in zip(st,pts) if p is None]))
        m[k]=[nm,st,ix,ptn or '',[p if p else s for p,s in zip(pts,st)]]
json.dump(D,open(C+'tree-data.json','w'),ensure_ascii=False,separators=(',',':'))
print('traduzidos por completo',ok,'de',tot)
for l in left:print('  falta:',l)
