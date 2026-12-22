import json,re,sys,os
sys.path.insert(0,'/tmp/claude-0/s/760956131925/scratchpad/mxr');import phnames
S='/tmp/claude-0/s/760956131925/scratchpad/'
B=[]
for f in 'abcdefgh':
    ns={};exec(open(S+f'nb/txt_{f}.py').read(),ns);B+=ns['B']
def lv(n):
    l=n.lower()
    if re.search(r'campaign|leveling|act |act\d|level 1|lvl 1|early campaign|mid campaign',l):return 'Campanha'
    if 'map' in l or 'early' in l:return 'Mapas (level 65+)'
    if re.search(r'aspir|budget|min.?max|late|bis',l):return 'Fim de jogo, itens caros'
    return 'Endgame'
def intro(n,b):
    k=lv(n)
    if k=='Campanha':return f'Campanha: siga as gemas e os itens desta aba enquanto sobe de level com {b["sk"]}.'
    if k.startswith('Mapas'):return 'Começo dos mapas: monte a versão básica da build e feche as resistências.'
    if k.startswith('Fim'):return 'Versão de fim de jogo com os itens mais caros do guia. Troque peça por peça.'
    return 'Versão de endgame da build, com os itens e gemas principais do guia.'
os.makedirs(S+'mxr/txt',exist_ok=True);out=[]
for b in B:
    d=json.load(open(S+'nb/survey.json'));row=next(r for r in d if r[0]==b['slug'])
    pid=row[1];x=json.load(open(S+f'mxr/p_{pid}.json'))['data'];x=json.loads(x) if isinstance(x,str) else x
    prof=[]
    for p in x['profiles']:
        st=(p['skills'].get('steps') or [])
        has=any(g.get('gems') for s in st for g in s.get('skills',[]))
        ev=(p['equipment'].get('variants') or [{}])
        hasi=any(v.get('items') for v in ev)
        if (has or hasi) and p['name'].strip() not in ('All','Variant 1'):prof.append(p['name'])
    fases={n:{'tab':phnames.ptph(n),'lv':lv(n),'main':b['sk'],'intro':intro(n,b),'faz':['Siga as gemas e os itens desta aba.','Feche as resistências elementais em 75%.'],'prio':[]} for n in prof}
    T={'slug':b['slug'],'t':b['t'],'tp':b['tp'],'author':b['author'],'sk':b['sk'],'tagc':{'starter':'League Starter','endgame':'Endgame','leveling':'Leveling'}[b['tipo']],'tipo':b['tipo'],'d':b['d'],
       'tag':b['tag'],'resumo':b['res'],'fortes':b['fortes'],'atencao':b['aten'],'dif':b['dif'],
       'comecar':{'tres':b['tres'],'pra':b['pra'],'nao':b['nao'],'passos':b['passos']},'jogar':{'clear':b['clear'],'boss':b['boss'],'def':b['dfs'],'pad':[]},
       'qa':b['qa'],'perfis':prof,'fases':fases}
    for n,v in (b.get('fz') or {}).items():
        if n in fases:fases[n].update(v)
    if b.get('mec'):T['mec']=b['mec']
    if b.get('sa'):T['skillsAll']=b['sa']
    json.dump(T,open(S+f'mxr/txt/{b["id"]}.json','w'),ensure_ascii=False)
    out.append((b['id'],b['slug']))
json.dump(out,open(S+'nb/todo.json','w'));print(len(out))
