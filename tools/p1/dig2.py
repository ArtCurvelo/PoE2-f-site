import re,sys
for slug in sys.argv[1:]:
    t=open('dig_'+slug+'.txt').read();t=re.sub(r'\n(?!#|- )',' ',t)
    print('=====',slug)
    i=t.find('Introduction');print('INTRO:',t[i+12:i+900].replace('\n',' '))
    for key,cap in [('Ascendancy',700),('Bandit',250),('Pantheon',250),('Gameplay',700),('Playstyle',600),('Rotation',500)]:
        m=re.search(r'\n#+ [^\n]*'+key+r'[^\n]*\n?([^#]{0,%d})'%cap,t)
        if m: print(key.upper()+':',re.sub(r'\s+',' ',m.group(0))[:cap])
