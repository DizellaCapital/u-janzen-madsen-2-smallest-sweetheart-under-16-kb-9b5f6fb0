import json,os,re
F=re.findall
P=r'[^\W_]+'
G=os.environ.get
I=G('MAKEFUN_INPUT_DIR','/input')
O=G('MAKEFUN_OUTPUT_DIR','/output')
W='happy sad tired anxious angry excited lonely bored'.split()
M='yay sorry rest breathe vent thrilling company game'.split()
n=os.listdir(I)[0]
c=json.load(open(I+'/'+n,encoding='utf-8'))
m=c['message']
h=c['history']
s={w.lower() for w in F(P,m) if len(w)>2}
r=[]
l=None
for x in h:
 if x[:5]=='user:':
  t=x[6:]
  if any(len(w)>2 and w.lower() in s for w in F(P,t)):
   r+=[w for w in F(P,t) if w!='I' and w[0].isupper()]
 elif x[:10]=='companion:':
  l=x[11:]
p='Oh %s, %s%s today.'%(c['name'],M[W.index(c['mood'])],' '+' '.join(r) if r else '')
if l and [w.lower() for w in F(P,p)]==[w.lower() for w in F(P,l)]:
 p=p[:-1]+' again.'
v=[w for w in F(P,m) if w!='I' and w[0].isupper()]
open(O+'/'+n[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':[' '.join(v)] if v else []})+'\n')
