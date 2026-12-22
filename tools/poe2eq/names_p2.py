"""Nome PT oficial e imagem de cada item/gema de PoE2 (poe2db em português)."""
import json,re,os,subprocess,html,time,concurrent.futures as cf
S='/tmp/claude-0/s/760956131925/scratchpad/'
M=json.load(open(S+'pt/map2.json'))
K=lambda t:re.sub(r'[^a-z0-9]','',t.lower())
MK={}
import urllib.parse as UP
for h,v in M.items():MK.setdefault(K(UP.unquote(h).replace('_',' ')),v)
CACHE=S+'mxr/eq/p2db_cache.json'
C=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def slug(n):return re.sub(r"[',]",'',n).replace(' ','_')
def fetch(n):
    if n in C:return C[n]
    for sl in (slug(n),n.replace(' ','_'),slug(n)+'_I'):
        f=S+'mxr/eq/pg_'+re.sub(r'[^A-Za-z0-9_-]','',sl)+'.html'
        if not os.path.exists(f):
            r=subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',f,'https://poe2db.tw/pt/'+sl])
            time.sleep(0.4)
            if r.returncode:continue
        s=open(f,encoding='utf-8',errors='ignore').read()
        t=re.search(r'<title>(.*?) - PoE2DB',s);im=re.search(r'og:image" content="([^"]+)"',s)
        if t:
            pt=html.unescape(t.group(1)).strip()
            if sl.endswith('_I') and not n.endswith(' I'):pt=re.sub(r' I$','',pt)
            C[n]={'pt':pt,'img':im.group(1) if im else ''};return C[n]
    C[n]={};return C[n]
def look(n):
    v=MK.get(K(n)) or MK.get(K(n+' I'))
    if v:
        o=dict(v)
        if K(n+' I') in MK and K(n) not in MK:o['pt']=re.sub(r' I$','',o['pt'])
        return o
    return None
if __name__=='__main__':
    names=set(json.load(open(S+'mxr/eq/names_maxroll.json')))|set(json.load(open(S+'mxr/eq/names_mob.json')))
    # gemas usadas nas builds
    import glob
    for f in glob.glob('/home/user/cyclone-duelist-estudo/builds/*.json'):
        if f.endswith('index.json'):continue
        b=json.load(open(f))
        for fa in b.get('fases',[]):
            for g in fa.get('gems',[]):names.add(g[0]);names.update(g[1])
    out={};miss=[]
    for n in sorted(names):
        v=look(n)
        if v:out[n]=v
        else:miss.append(n)
    print('no dicionário',len(out),'faltando',len(miss))
    with cf.ThreadPoolExecutor(3) as ex:res=list(ex.map(fetch,miss))
    for n,v in zip(miss,res):
        if v.get('pt') and '_' not in v['pt']:out[n]=v
    for n in [n for n in names if n not in out]:
        m=re.match(r'^(.*?)\s+(I{1,3}|IV|V|Four)$',n) or re.match(r'^(.*?)\s*(\(.*\))$',n)
        if m:
            v=look(m.group(1))
            if v:out[n]={'pt':re.sub(r' I+$','',v['pt'])+' '+m.group(2).replace('Four','IV'),'img':v.get('img','')}
    json.dump(C,open(CACHE,'w'),ensure_ascii=False)
    still=[n for n in names if n not in out]
    print('total',len(out),'sem tradução',len(still),still[:60])
    json.dump(out,open(S+'mxr/eq/p2names.json','w'),ensure_ascii=False,indent=0)
