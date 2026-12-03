import json,os,re
M="happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game".split()
def w(s):return re.findall(r'[^\W_]+',s)
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
c=json.load(open(I+'/'+f))
s=c['message']
g={x.lower()for x in w(s)if len(x)>2}
r=[]
for t in c['history']:
 if t[0]=='u':
  z=w(t[6:])
  if any(2<len(x)and x.lower()in g for x in z):
   for y in z:
    if y!='I'and y[0].isupper()and y not in r:r.append(y)
p=f'Oh {c["name"]}, {M[M.index(c["mood"])+1]}!'
if r:p+=' I remember '+' '.join(r)+'.'
p+=" I'm here."
e=['']
for y in dict.fromkeys(x for x in w(s)if x!='I'and x[0].isupper()):
 if len(e[-1])+len(y)>99:e.append(y)
 else:e[-1]=(e[-1]+' '+y).strip()
if not e[0]:e.pop(0)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e}))
