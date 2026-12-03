import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
S=lambda s:' '.join(w.lower()for w in W(s))
D={'h':'yay','s':'sorry','t':'rest','x':'breathe','g':'vent','e':'thrilling','l':'company','b':'game'}
os.umask(0o022);os.makedirs('/output',exist_ok=1)
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  c=json.load(open('/input/'+f,encoding='utf-8'))
  M={w.lower()for w in W(c['message'])if len(w)>2}
  R=[];P=''
  for h in c['history']:
   if h[:6]=='user: ':
    t=h[6:]
    if any(len(w)>2 and w.lower()in M for w in W(t)):R+=N(t)
   else:P=h[11:]
  m=c['mood'];r=c['name']+', '+D[m[2]if m[0]=='a'else m[0]]+'.'
  if R:r+=' '+' '.join(dict.fromkeys(R))+'.'
  if S(r)==S(P):r+=' again.'
  E=['']
  for n in dict.fromkeys(N(c['message'])):
   if len(E[-1])+len(n)>99:E+=['']
   E[-1]+=(' 'if E[-1]else'')+n
  open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':[x for x in E if x][:10]})+'\n')
