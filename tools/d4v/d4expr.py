"""Avalia as fórmulas dos tooltips de skill do D4 (rank sLevel). Retorna None se depender de algo desconhecido."""
import re,math
class U(Exception):pass
TOK=re.compile(r'\s*(?:(\d+\.?\d*(?:e-?\d+)?)|([A-Za-z_][A-Za-z_0-9]*)|(==|!=|<=|>=|&&|\|\||[-+*/(),?:<>!]))')
def h(s):
    x=0
    for c in s.lower():x=(x*33+ord(c))&0xffffffff
    return x
class P:
    def __init__(s,src,ctx):
        s.t=[];i=0;src=str(src)
        while i<len(src):
            m=TOK.match(src,i)
            if not m or m.end()==i:
                if src[i:].strip()=='':break
                raise U('tok '+src[i:])
            s.t.append(m.group(1) or m.group(2) or m.group(3));i=m.end()
        s.i=0;s.c=ctx
    def pk(s):return s.t[s.i] if s.i<len(s.t) else None
    def nx(s):v=s.pk();s.i+=1;return v
    def ex(s,v):
        if s.nx()!=v:raise U('exp '+v)
    def tern(s):
        c=s.orr()
        if s.pk()=='?':
            s.nx();a=s.tern();s.ex(':');b=s.tern();return a if c else b
        return c
    def orr(s):
        v=s.andd()
        while s.pk()=='||':s.nx();w=s.andd();v=1 if (v or w) else 0
        return v
    def andd(s):
        v=s.cmp()
        while s.pk()=='&&':s.nx();w=s.cmp();v=1 if (v and w) else 0
        return v
    def cmp(s):
        v=s.add()
        while s.pk() in('==','!=','<','>','<=','>='):
            o=s.nx();w=s.add();v=int({'==':v==w,'!=':v!=w,'<':v<w,'>':v>w,'<=':v<=w,'>=':v>=w}[o])
        return v
    def add(s):
        v=s.mul()
        while s.pk() in('+','-'):
            o=s.nx();w=s.mul();v=v+w if o=='+' else v-w
        return v
    def mul(s):
        v=s.un()
        while s.pk() in('*','/'):
            o=s.nx();w=s.un()
            if o=='*':v*=w
            else:
                if w==0:raise U('div0')
                v/=w
        return v
    def un(s):
        if s.pk()=='-':s.nx();return -s.un()
        if s.pk()=='+':s.nx();return s.un()
        if s.pk()=='!':s.nx();return 0 if s.un() else 1
        return s.at()
    def at(s):
        t=s.nx()
        if t is None:raise U('eof')
        if t=='(':
            v=s.tern();s.ex(')');return v
        if re.match(r'\d',t):return float(t)
        if s.pk()=='(':
            s.nx();a=[]
            if s.pk()!=')':
                a.append(s.tern())
                while s.pk()==',':s.nx();a.append(s.tern())
            s.ex(')');return s.fn(t,a)
        return s.var(t)
    def fn(s,f,a):
        c=s.c
        if f=='Table':
            T=c['tables'][int(a[0])];i=int(a[1]);return T[i] if i<len(T) else T[-1]
        if f in('Mod','AffixIsEquipped','HasKeyword','PowerIsEquipped'):return 0
        if f=='GetBonusMaxChargesForPower':return 0
        if f=='SkillRank':return s.c['lvl']
        if f=='Pow':return a[0]**a[1]
        if f=='Min':return min(a)
        if f=='Max':return max(a)
        if f=='Floor':return math.floor(a[0])
        if f=='Ceil':return math.ceil(a[0])
        if f=='Round':return round(a[0])
        if f=='Abs':return abs(a[0])
        if f in('RandomFloat','RandomInt'):raise U('rand')
        raise U('fn '+f)
    def var(s,v):
        if v=='sLevel':return s.c['lvl']
        raise U('var '+v)
def ev(src,ctx):
    if isinstance(src,(int,float)):return float(src)
    p=P(src,ctx);v=p.tern()
    if p.pk() is not None:raise U('rest')
    return v
def safe(src,ctx):
    try:return ev(src,ctx)
    except U:return None
    except (ZeroDivisionError,OverflowError,IndexError,ValueError,TypeError):return None
