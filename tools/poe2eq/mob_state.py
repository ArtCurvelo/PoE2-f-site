import json
def state(f):
    s=open(f,encoding='utf-8').read();i=s.index('window.__PRELOADED_STATE__');j=s.index('=',i)+1;k=s.index('</script>',j)
    return json.loads(s[j:k].strip().rstrip(';'))
