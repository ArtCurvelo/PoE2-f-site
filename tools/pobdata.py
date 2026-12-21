"""Leitura dos dados do Path of Building (PoE2): stats, bases, gemas e uniques."""
import re, json, os, glob
D = '/tmp/claude-0/s/760956131925/scratchpad/dl/pob/src/Data/'
CACHE = '/tmp/claude-0/s/760956131925/scratchpad/mxr/pobcache.json'

def lua_parse(s):
    """Parser mínimo de tabelas Lua (só o que os arquivos do PoB usam)."""
    i = 0; n = len(s)
    def ws():
        nonlocal i
        while i < n:
            if s[i] in ' \t\r\n,;': i += 1
            elif s.startswith('--', i):
                j = s.find('\n', i); i = n if j < 0 else j
            else: break
    def val():
        nonlocal i
        ws()
        c = s[i]
        if c == '{': return table()
        if c == '"' or c == "'":
            q = c; i += 1; out = []
            while s[i] != q:
                if s[i] == '\\': out.append(s[i+1]); i += 2
                else: out.append(s[i]); i += 1
            i += 1; return ''.join(out)
        if s.startswith('[[', i):
            j = s.index(']]', i); v = s[i+2:j]; i = j+2; return v
        m = re.compile(r'-?\d+(?:\.\d+)?(?:e-?\d+)?|true|false|nil|[A-Za-z_][A-Za-z_0-9.]*').match(s, i)
        t = m.group(0); i = m.end()
        if t == 'true': return True
        if t == 'false': return False
        if t == 'nil': return None
        try: return int(t)
        except ValueError:
            try: return float(t)
            except ValueError: return t
    def table():
        nonlocal i
        i += 1; arr = []; d = {}
        while True:
            ws()
            if s[i] == '}': i += 1; break
            if s[i] == '[' and not s.startswith('[[', i):
                i += 1; k = val(); ws(); i += 1; ws(); i += 1  # ] =
                d[k] = val()
            else:
                m = re.compile(r'([A-Za-z_][A-Za-z_0-9]*)\s*=(?!=)').match(s, i)
                if m: i = m.end(); d[m.group(1)] = val()
                else: arr.append(val())
        if d and not arr:
            if all(isinstance(k, int) for k in d): return [d[k] for k in sorted(d)]
            return d
        if arr and not d: return arr
        for j, v in enumerate(arr): d[j+1] = v
        return d
    j = s.index('return'); i = j + 6; ws()
    if s.startswith('function', i):
        return None
    return val()

def build_cache():
    st = lua_parse(open(D+'StatDescriptions/stat_descriptions.lua', encoding='utf-8').read())
    # st: lista de descrições + no final um dict de índice (stat -> número)
    descs = {}
    for e in (st if isinstance(st, list) else [v for k, v in st.items() if isinstance(k, int)]):
        if not isinstance(e, dict) or 'stats' not in e: continue
        vars_ = e[1] if 1 in e else (e.get('1') or [])
        descs['|'.join(e['stats'])] = {'stats': e['stats'], 'v': vars_ if isinstance(vars_, list) else [vars_]}
    bases = {}
    for f in glob.glob(D+'Bases/*.lua'):
        for m in re.finditer(r'itemBases\["([^"]+)"\] = \{\s*name = "([^"]+)",\s*type = "([^"]+)"', open(f, encoding='utf-8').read()):
            bases[m.group(1)] = [m.group(2), m.group(3)]
    gems = {}
    g = open('/tmp/claude-0/s/760956131925/scratchpad/dl/Gems.lua', encoding='utf-8').read()
    for m in re.finditer(r'\["([^"]+)"\] = \{\s*name = "([^"]+)"', g):
        gems[m.group(1)] = m.group(2)
    json.dump({'descs': descs, 'bases': bases, 'gems': gems}, open(CACHE, 'w'))

if not os.path.exists(CACHE): build_cache()
C = json.load(open(CACHE))
BYSTAT = {}
for k, d in C['descs'].items():
    for s in d['stats']: BYSTAT.setdefault(s, []).append(d)

H = {'negate': lambda x: -x, 'per_minute_to_per_second': lambda x: round(x/60, 1), 'milliseconds_to_seconds': lambda x: round(x/1000, 2),
     'divide_by_one_hundred': lambda x: round(x/100, 2), 'negate_and_double': lambda x: -2*x, 'double': lambda x: 2*x,
     'times_twenty': lambda x: 20*x, 'divide_by_five': lambda x: round(x/5, 1), 'deciseconds_to_seconds': lambda x: round(x/10, 1)}

def _ok(lim, v):
    if lim is None: return True
    lo, hi = (lim + ['#', '#'])[:2] if isinstance(lim, list) else ('#', '#')
    return (lo == '#' or v >= lo) and (hi == '#' or v <= hi)

SKIPS = ('dummy_stat', 'banished_', 'display_', 'visual_', 'local_weapon_implicit_hidden', 'local_level_requirement_override', 'local_hand_wraps_player_level', 'number_of_stackable_unique_jewels', 'local_maximum_mods_allowed')
LOC = {'local_physical_damage_+%': '{0}% increased Physical Damage', 'local_charges_used_+%': '{0}% increased Charges per use',
       'local_jewel_effect_base_radius': 'Radius: {0}', 'local_flask_duration_+%': '{0}% increased Duration', 'global_defences_+%': '{0}% increased Global Defences',
       'chill_duration_+%': '{0}% increased Chill Duration', 'base_number_of_crossbow_bolts': 'Loads {0} additional bolt(s)',
       'local_hand_wraps_evasion_rating_per_level': '+{0} Evasion Rating per Level', 'local_hand_wraps_energy_shield_per_level': '+{0} Energy Shield per Level'}
def _pre(stats):
    st = dict(stats); out = []
    for k in list(st):
        if k not in st: continue
        if k.startswith(SKIPS): st.pop(k); continue
        m = __import__('re').match(r'(local_|attack_|thorns_|allies_in_presence_attack_)?minimum_(?:added|base)_(\w+?)_damage$', k) or __import__('re').match(r'(local_|attack_|thorns_|allies_in_presence_attack_)?minimum_added_(\w+?)_attack_damage', k)
        if m:
            k2 = k.replace('minimum', 'maximum', 1)
            if k2 in st:
                pre, t = m.group(1) or '', m.group(2).replace('_', ' ').title()
                lo, hi = st.pop(k), st.pop(k2)
                if pre == 'thorns_': out.append(f'{lo} to {hi} {t} Thorns damage')
                elif pre == 'allies_in_presence_attack_': out.append(f'Allies in your Presence deal {lo} to {hi} added Attack {t} Damage')
                elif pre == 'attack_': out.append(f'Adds {lo} to {hi} {t} damage to Attacks')
                else: out.append(f'Adds {lo} to {hi} {t} Damage')
                continue
        if k in LOC:
            v = st.pop(k)
            if v == 0: continue
            t = LOC[k]
            if v < 0 and 'increased' in t: t = t.replace('increased', 'reduced'); v = -v
            out.append(t.format(v))
    return out, st

def fmt(stats):
    pre, stats = _pre(stats)
    return pre + _fmt(stats)

def _fmt(stats):
    """stats: dict stat_id -> valor. Devolve linhas de texto em inglês."""
    left = dict(stats); out = []
    for sid in list(stats):
        if sid not in left: continue
        cands = sorted(BYSTAT.get(sid, []), key=lambda d: -len(d['stats']))
        done = False
        for d in cands:
            if not all(s in left or s in stats for s in d['stats']): continue
            vals = [stats.get(s, 0) for s in d['stats']]
            for var in d['v']:
                if not isinstance(var, dict): continue
                lims = var.get('limit') or []
                if not all(_ok(lims[j] if j < len(lims) else None, vals[j]) for j in range(len(vals))): continue
                vv = list(vals)
                for h in (var.get(1) and [var[1]] if isinstance(var.get(1), dict) else []) + [x for x in (var.get('_h') or [])]:
                    pass
                hs = [x for k2, x in var.items() if str(k2).isdigit() and isinstance(x, dict) and 'k' in x]
                for h in hs:
                    j = h.get('v', 1) - 1
                    hk = re.sub(r'_\d+dp(_if_required)?$', '', h['k'])
                    if 0 <= j < len(vv) and hk in H: vv[j] = H[hk](vv[j])
                if any(h.get('k') in ('passive_hash', 'passive_keystone_index') for h in hs): continue
                t = var.get('text', '')
                def rep(m):
                    j = int(m.group(1)); f = m.group(2) or ''
                    x = vv[j] if j < len(vv) else 0
                    if isinstance(x, float) and x.is_integer(): x = int(x)
                    return (f'+{x}' if x >= 0 else str(x)) if f == '+d' else str(x)
                t = re.sub(r'\{(\d+)(?::([^}]*))?\}', rep, t)
                out.append(t); done = True
                for s in d['stats']: left.pop(s, None)
                break
            if done: break
        if not done and sid in left:
            left.pop(sid)
            if sid.startswith(('local_unique', 'unique_jewel', 'mod_granted_passive', '__')) or sid.endswith('_hash'): continue
            out.append(sid.replace('_', ' ') + f': {stats[sid]}')
    return out

def gem_name(gid):
    n = C['gems'].get(gid) or C['gems'].get(gid.replace('/Gem/', '/Gems/')) or C['gems'].get(gid.replace('/Gems/', '/Gem/'))
    if n: return n
    b = gid.split('/')[-1]
    b = re.sub(r'^(SkillGem|SupportGem|Gem)', '', b)
    suf = ''
    for w, r in (('Three', ' III'), ('Two', ' II'), ('One', ' I')):
        if b.endswith(w): b = b[:-len(w)]; suf = r; break
    return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', b) + suf

def base_name(bid):
    b = C['bases'].get(bid)
    return b[0] if b else bid.split('/')[-1]

if __name__ == '__main__':
    print(len(C['descs']), len(C['bases']), len(C['gems']))
    print(fmt({'base_maximum_life': 78, 'base_resist_all_elements_%': 11, 'attack_minimum_added_cold_damage': 7, 'attack_maximum_added_cold_damage': 13, 'mana_regeneration_rate_+%': 33, 'maximum_energy_shield_+%': -20, 'local_flask_gain_X_charges_every_minute': 300}))
    print(gem_name('Metadata/Items/Gem/SkillGemIceShot'), '|', gem_name('Metadata/Items/Gems/SupportGemPrimalArmamentTwo'), '|', base_name('Metadata/Items/Rings/FourRing5'))
