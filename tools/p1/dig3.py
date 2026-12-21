import re,sys,html
SEL=sys.argv[1:]
for slug in SEL:
    s=open('raw/'+slug+'.html',errors='replace').read()
    t=open('dig_'+slug+'.txt').read()
    def sec(name,nxt):
        i=t.find('\n'+name+'\n');j=t.find('\n## ',i+5) if i>=0 else -1
        return t[i:j] if i>=0 else ''
    def first(blk,n):
        return '\n'.join(blk.split('\n')[:n])
    print('=====',slug)
    t2=re.sub(r'\n(?!- )',' ',t)
    i=t2.find('Introduction');print('INTRO+:',t2[i+12:i+1200])
    sk=sec('Skills','');print('SKILLS:',re.sub(r'\n(?!- )',' ',sk)[:1100])
    a=sec('Ascendancy','')
    k=a.find('Ascendancy Order');print('ASC:',re.sub(r'\n(?!- )',' ',a[k:k+900]))
    pb=sec('Pantheon and Bandits','');print('PB:',pb[:300].replace('\n',' '))
