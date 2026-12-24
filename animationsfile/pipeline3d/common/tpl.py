# shots.tpl -> shots3.js : @7 = start frame of line 7, @7e = its end, @NF = last frame; @7+12 works; shot starts must be [@..., (computed)
import re,json,sys
m=json.load(open('mk.json'))
def f(x):
    k,e,o=x.group(1),x.group(2),x.group(3);v=m['NF'] if k=='NF' else (m['e'] if e else m['s'])[int(k)]
    return str(v+int(o or 0))
for a,b in(('shots.tpl','shots3.js'),('helpers.tpl','helpers3.js')):
    try:s=open(a).read()
    except FileNotFoundError:continue
    open(b,'w').write(re.sub(r'@(NF|\d+)(e?)([+-]\d+)?',f,re.sub(r'(?<=-)@(NF|\d+)(e?)(?=[+-])',lambda x:str(m['NF'] if x.group(1)=='NF' else (m['e'] if x.group(2) else m['s'])[int(x.group(1))]),s)))
