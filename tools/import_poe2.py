"""Importa uma build de PoE2 do Maxroll (guia + planner) para o formato de build do site.
Uso: python3 import_poe2.py <slug-do-guia> <id-no-site>
Lê textos em português de txt/<id>.json (escritos à mão) e junta com os dados do planner."""
import sys, os, re, json, html, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pobdata
H = os.path.dirname(os.path.abspath(__file__))
SITE = '/home/user/cyclone-duelist-estudo/'
TREE = json.load(open(H + '/../dl/tree_us.json'))
TN = TREE['nodes']
ASCN = {a['id']: (c['name'], a['name']) for c in TREE['classes'] for a in c.get('ascendancies', []) if a.get('name')}
OURN = {n[0] for n in json.load(open(SITE + 'tree-data.json'))['nodes']}
SK = {x['n']: x for x in json.load(open(SITE + 'skills-data.json'))}
SP = {x['n']: x for x in json.load(open(SITE + 'supports-data.json'))}
_NK = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
GN = {_NK(n): n for n in list(SK) + list(SP)}
def gname(gid):
    n = pobdata.gem_name(gid)
    return GN.get(_NK(n), n)

SLOT = [('Weapon', 'Arma (Set 1)'), ('Offhand', 'Off-hand (Set 1)'), ('Weapon2', 'Arma (Set 2)'), ('Offhand2', 'Off-hand (Set 2)'),
        ('Helm', 'Helmet'), ('BodyArmour', 'Body Armour'), ('Gloves', 'Gloves'), ('Boots', 'Boots'), ('Belt', 'Belt'), ('Amulet', 'Amulet'),
        ('Ring', 'Ring (esquerda)'), ('Ring2', 'Ring (direita)'), ('Flask1', 'Life Flask'), ('Flask2', 'Mana Flask'),
        ('Charm1', 'Charm 1'), ('Charm2', 'Charm 2'), ('Charm3', 'Charm 3')]
SLOTPT = dict(SLOT)
SLOTNM = {'Weapon': 'Arma', 'Offhand': 'Off-hand', 'Weapon2': 'Arma (Set 2)', 'Offhand2': 'Off-hand (Set 2)', 'Helm': 'Helmet', 'BodyArmour': 'Body Armour',
          'Gloves': 'Gloves', 'Boots': 'Boots', 'Belt': 'Belt', 'Amulet': 'Amulet', 'Ring': 'Rings', 'Ring2': None, 'Flask1': 'Flasks', 'Flask2': None,
          'Charm1': 'Charms', 'Charm2': None, 'Charm3': None}

def get(url, f):
    if not os.path.exists(f): subprocess.run(['curl', '-s', '-o', f, url], check=True)
    return f

def flat(h):
    out = []
    def go(x):
        if isinstance(x, int): out.append(x)
        elif isinstance(x, dict):
            if isinstance(x.get('id'), int): out.append(x['id'])
            for y in x.get('add', []): go(y)
            for y in x.get('remove', []):
                y = y.get('id') if isinstance(y, dict) else y
                while y in out: out.remove(y)
        elif isinstance(x, list):
            for y in x: go(y)
    go(h)
    return list(dict.fromkeys(out))

def lvl_of(name, i, n):
    s = name.lower()
    table = [('act 1', 1), ('level 1', 1), ('lvl 1', 1), ('early campaign', 1), ('campaign', 1), ('leveling', 1), ('act 2', 15), ('act 3', 28),
             ('act 4', 40), ('act 5', 50), ('mid campaign', 30), ('lvl 45', 45), ('lvl 54', 54), ('early map', 65), ('early', 65), ('map', 65),
             ('mid', 75), ('hybrid', 75), ('endgame', 85), ('end game', 85), ('late', 85), ('aspirational', 92), ('high budget', 92),
             ('min max', 95), ('swap', 80)]
    for k, v in table:
        if k in s: return v
    return [1, 65, 85, 92, 95][min(i, 4)]

def gtxt(x):
    """Texto do widgetNotes (formato Lexical) para texto simples."""
    out = []
    def walk(n):
        if isinstance(n, dict):
            if n.get('type') == 'text': out.append(n.get('text', ''))
            for c in n.get('children', []): walk(c)
            if n.get('type') in ('paragraph', 'heading', 'listitem'): out.append('\n')
        elif isinstance(n, list):
            for c in n: walk(c)
    walk(x)
    return re.sub(r'\n{2,}', '\n', ''.join(out)).strip()

def stat_name(sid):
    if re.search(r'(minimum|maximum)_(added|base)_', sid):
        lo, hi = sid.replace('maximum', 'minimum', 1), sid.replace('minimum', 'maximum', 1)
        t = pobdata.fmt({lo: 10, hi: 20})
    else:
        t = pobdata.fmt({sid: 10})
    if not t: return None
    t = t[0]
    t = re.sub(r'[+-]?\d+(\.\d+)?', '', t).replace('  ', ' ').strip()
    t = re.sub(r'^(to|Adds to)\s+', '', t)
    t = t.replace('{}', '').replace(' to  ', ' ').replace('Adds to ', 'Added ').strip(' ,:')
    return t[:1].upper() + t[1:]

UQ = {}
for _f in __import__('glob').glob(H + '/../dl/pob/src/Data/Uniques/*.lua'):
    for _m in re.finditer(r'\[\[\s*\n([^\n]+)\n([^\n]+)\n', open(_f, encoding='utf-8').read()):
        UQ.setdefault(_m.group(2).strip(), []).append(_m.group(1).strip())
def item(it):
    nm = it.get('name') if it.get('rarity') == 'unique' else None
    if it.get('rarity') == 'unique' and not nm:
        c = UQ.get(pobdata.base_name(it['base']), [])
        nm = c[0] if len(c) == 1 else None
    base = pobdata.base_name(it['base'])
    st = it.get('stats', {})
    lines = []
    for k in ('enchant', 'implicit', 'explicit', 'crafted', 'fractured'):
        lines += pobdata.fmt(st.get(k) or {})
    runes = pobdata.fmt(st.get('rune') or {})
    socks = [pobdata.base_name(s) if isinstance(s, str) else (pobdata.base_name(s.get('base', '')) if isinstance(s, dict) and s.get('base') else '') for s in it.get('sockets', [])]
    socks = [s for s in socks if s and ' ' in s and not s.startswith('Metadata')]
    return {'name': nm or base, 'base': base, 'u': it.get('rarity') == 'unique', 'lines': lines, 'runes': runes, 'socks': socks}

def run(slug, sid):
    g = open(get(f'https://maxroll.gg/poe2/build-guides/{slug}', f'{H}/g_{slug}.html'), encoding='utf-8').read()
    pid = [i for i in dict.fromkeys(re.findall(r'poe2/planner/([a-z0-9]{8})(?![a-z0-9-])', g)) if re.search(r'\d', i)][0]
    d = json.load(open(get(f'https://planners.maxroll.gg/profiles/poe2/{pid}', f'{H}/p_{pid}.json')))
    x = d['data']; x = json.loads(x) if isinstance(x, str) else x
    T = json.load(open(f'{H}/txt/{sid}.json'))
    P = x['profiles']
    keep = T.get('perfis') or [p['name'] for p in P]
    P = [p for p in P if p['name'] in keep]
    _q = [p['ascendancy'] for p in P if p.get('ascendancy') in ASCN]
    ascid = _q[-1]
    cls, ascN = ASCN[ascid]
    items = x['items']
    # nós da ascendência
    an = {int(k): v for k, v in TN.items() if k.isdigit() and v.get('ascendancyName') == ascid}
    def typ(v):
        if v.get('isAscendancyStart'): return 5
        if v.get('isKeystone'): return 2
        if v.get('isNotable'): return 1
        if v.get('isJewelSocket'): return 3
        return 0
    ascNodes = [[k, round(v['x']), round(v['y']), typ(v), [v.get('name', ''), v.get('stats', [])], -1] for k, v in an.items() if 'x' in v]
    ascEdges = []
    for k, v in an.items():
        for o in v.get('out', []):
            if int(o) in an: ascEdges.append([k, int(o)])
    fases = []; phLv = []; used = set()
    for i, p in enumerate(P):
        fid = re.sub(r'[^a-z0-9]+', '-', p['name'].lower()).strip('-') or f'f{i}'
        while fid in used: fid += 'x'
        used.add(fid)
        pv = p['passives']['variants'][p['passives'].get('active', 0)] if p['passives'].get('variants') else {'history': []}
        hist = flat(pv.get('history', []))
        m = [n for n in hist if str(n) in TN and not TN[str(n)].get('ascendancyName')]
        a = [n for n in hist if str(n) in TN and TN[str(n)].get('ascendancyName') == ascid]
        miss = [n for n in m if n not in OURN]
        nt = [TN[str(n)]['name'] for n in m if TN[str(n)].get('isNotable') or TN[str(n)].get('isKeystone')]
        asc = [TN[str(n)]['name'] for n in a if TN[str(n)].get('isNotable')]
        # gemas
        steps = p['skills'].get('steps') or []
        step = steps[-1] if steps else {'skills': []}
        gems = []
        for grp in step.get('skills', []):
            gs = [gg for gg in grp.get('gems', []) if gg and gg.get('id')]
            if not gs: continue
            names = [gname(gg['id']) for gg in gs]
            main = names[0]
            ws = grp.get('weaponSet')
            gems.append([main, names[1:], gs[0].get('level'), 'set1' if ws == 1 else 'set2' if ws == 2 else None])
        # equipamento
        ev = p['equipment']['variants'][p['equipment'].get('active', 0)] if p['equipment'].get('variants') else {'items': {}}
        gear = []; eqp = []; slots = []
        for key, lab in SLOT:
            iid = ev.get('items', {}).get(key)
            if iid is None or str(iid) not in items: continue
            it = item(items[str(iid)])
            gear.append([lab, it['name'], 1 if it['u'] else 0, it['lines'], it['runes'] + it['socks']])
        pr = ev.get('priority') or {}
        for key, lab in SLOT:
            nmx = SLOTNM.get(key)
            if not nmx or key not in pr: continue
            ids = [o['id'] for o in (pr[key].get('required') or []) + (pr[key].get('optional') or [])]
            sts = [s for s in dict.fromkeys(stat_name(i) for i in ids) if s][:6]
            if sts: slots.append([nmx, '', sts])
        notes = gtxt((p.get('widgetNotes') or {}).get('skills')) if p.get('widgetNotes') else ''
        tp = (T.get('fases') or {}).get(p['name'], {})
        lv = tp.get('lv0') or lvl_of(p['name'], i, len(P))
        if phLv and lv <= phLv[-1][0]: lv = phLv[-1][0] + 1
        phLv.append([lv, fid])
        rot = tp.get('rot') or [gm[0] for gm in gems[:4]]
        fases.append({'id': fid, 'tab': tp.get('tab', p['name']), 'lv': tp.get('lv', ''), 'main': tp.get('main', ''), 'intro': tp.get('intro', ''),
                      'faz': tp.get('faz', []), 'gearNote': tp.get('gearNote', []), 'prio': tp.get('prio', []), 'fonte': [], 'supOrd': [],
                      'lvP': tp.get('lvP', []), 'qP': [], 'rot': rot, 'gemNote': tp.get('gemNote', []), 'treeNote': tp.get('treeNote', ''),
                      'nt': nt, 'asc': asc, 'tree': {'m': m, 's1': [], 's3': [], 'a': a}, 'req': [], 'gems': gems, 'gear': gear,
                      'eqp': [], 'slots': slots, 'spirit': tp.get('spirit', []), 'ws': [], '_miss': len(miss), '_notes': notes[:4000]})
    # skills usadas (todas as fases) com descrição em PT do jogo
    allsk = list(dict.fromkeys(gm[0] for f in fases for gm in f['gems']))
    gl = [[n, (SK.get(n) or {}).get('p', '')] for n in allsk if (SK.get(n) or {}).get('p')]
    TPM = json.load(open(H + '/tp.json')) if os.path.exists(H + '/tp.json') else {}
    out = {'id': sid, 't': T['t'], 'tp': T.get('tp') or TPM.get(sid, ''), 'cls': cls, 'ascN': ascN, 'author': T.get('author', 'Maxroll'), 'src': f'https://maxroll.gg/poe2/build-guides/{slug}',
           'planner': f'https://maxroll.gg/poe2/planner/{pid}', 'ver': T.get('ver', '1.0'), 'tag': T['tag'], 'imp': 1, 'upd': d.get('date', '')[:10],
           'resumo': T['resumo'], 'fortes': T['fortes'], 'atencao': T['atencao'], 'gl': T.get('gl') or gl[:10],
           'fases': fases, 'ascNodes': ascNodes, 'ascEdges': ascEdges, 'icons': {}, 'icCols': 1, 'video': T.get('video', ''),
           'dif': T['dif'], 'comecar': T['comecar'], 'mec': T.get('mec', []), 'beg': {}, 'jogar': T['jogar'],
           'skillsAll': T.get('skillsAll') or [[n, '', ''] for n in allsk], 'uniques': T.get('uniques', []), 'qa': T.get('qa', []),
           'links': [['Guia original (Maxroll)', f'https://maxroll.gg/poe2/build-guides/{slug}'], ['Planner da build (Maxroll)', f'https://maxroll.gg/poe2/planner/{pid}']] + T.get('links', []),
           'phLv': phLv}
    edc = json.load(open(SITE + 'builds/edc-infernalist.json'))
    out['quests'] = edc['quests']
    for f in fases:
        f.pop('_notes', None); f.pop('_miss', None)
    json.dump(out, open(SITE + f'builds/{sid}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    ix = SITE + 'builds/index.json'
    L = json.load(open(ix)) if os.path.exists(ix) else []
    L = [e for e in L if e['id'] != sid]
    L.append({'id': sid, 'game': 'poe2', 't': T['t'], 'cls': cls, 'asc': ascN, 'sk': T.get('sk') or (fases[-1]['gems'][0][0] if fases[-1]['gems'] else ''),
              'd': (json.load(open(H + '/ds.json')).get(sid) if os.path.exists(H + '/ds.json') else None) or T.get('d', T['resumo'][0]), 'tag': T.get('tagc', 'Maxroll'), 'tabs': [f['tab'] for f in fases], 'ver': out['ver'], 'upd': out['upd'],
              'author': out['author'], 'src': out['src'], 'x': (SK.get(T.get('sk') or '') or {}).get('x'), 'tipo': T.get('tipo', 'starter'), 'tp': out['tp']})
    json.dump(L, open(ix, 'w'), ensure_ascii=False, indent=0)
    return out

def digest(slug):
    """Resumo do guia e das notas do planner, para escrever os textos em PT."""
    g = open(get(f'https://maxroll.gg/poe2/build-guides/{slug}', f'{H}/g_{slug}.html'), encoding='utf-8').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', g, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t)); t = re.sub(r'\s+', ' ', t)
    pid = [i for i in dict.fromkeys(re.findall(r'poe2/planner/([a-z0-9]{8})(?![a-z0-9-])', g)) if re.search(r'\d', i)][0]
    d = json.load(open(get(f'https://planners.maxroll.gg/profiles/poe2/{pid}', f'{H}/p_{pid}.json')))
    x = d['data']; x = json.loads(x) if isinstance(x, str) else x
    a = (x.get('author') or {})
    print('AUTHOR', json.dumps(a)[:200])
    print('PROFILES', [(p['name'], ASCN.get(p['ascendancy'])) for p in x['profiles']])
    for p in x['profiles']:
        st = (p['skills'].get('steps') or [{}])[-1]
        print('==', p['name'], '| gems:', [[pobdata.gem_name(gg['id']) for gg in grp.get('gems', []) if gg] for grp in st.get('skills', [])][:8])
    i = t.find(' Build Guide '); print('GUIDE', t[i:i + 9000])

if __name__ == '__main__':
    if sys.argv[1] == 'digest': digest(sys.argv[2])
    else:
        o = run(sys.argv[1], sys.argv[2])
        for f in o['fases']: print(f['id'], f['tab'], 'gems', len(f['gems']), 'gear', len(f['gear']), 'tree', len(f['tree']['m']), 'asc', f['tree']['a'], 'slots', len(f['slots']))
