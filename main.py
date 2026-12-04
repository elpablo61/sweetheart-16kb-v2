import json,os,re
F=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I'and w[0].isupper()
L=lambda s:' '.join(x.lower()for x in F(s))
try:f=sorted(x for x in os.listdir('/input')if x[-3:]=='.in')[0]
except:exit()
d=json.load(open('/input/'+f))
n,m,h,s=d.values()
q={w.lower()for w in F(s)if len(w)>2}
R=[]
for l in h:
 if l[0]=='u'and any(w.lower()in q for w in F(l[6:])):
  R+=[w for w in F(l[6:])if N(w)and w not in R]
M='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
w=M[M.index(m)+1]
r=' and '.join(R)or'you, always'
p=f'{n}, {w}! thinking of {r}.'
c=[l[11:]for l in h if l[0]=='c']
if c and L(p)==L(c[-1]):p+=' again'
e=[x for x in F(s)if N(x)]
os.makedirs('/output',exist_ok=1)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':e}))
