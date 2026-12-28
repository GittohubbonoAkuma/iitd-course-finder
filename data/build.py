"""Builds ../courses.json and ../programmes.json from the text files in this folder.

Course line: number|title|LTP (blank = 3-0-0)|(unused)|maths 0-3|overlapping codes
Prerequisites are in prerequisites.txt; "?" means IITD's site shows a blank or broken entry.
"""
import re,json,collections,pathlib
rows={};H=pathlib.Path(__file__).parent;ROOT=H.parent
for f in ('courses-a-h','courses-m-z'):
  p=''
  for ln in (H/(f+'.txt')).read_text(encoding='utf-8').splitlines():
    if ln[0]=='#':p=ln[1:];continue
    a=ln.split('|');assert len(a) in(5,6),ln
    c=p+a[0];assert re.fullmatch(r'[A-Z]{3}\d{4}',c) and c not in rows,ln
    l=a[2] or '300';l=l.split('-') if '-' in l else list(l);assert len(l)==3,ln
    rows[c]=dict(c=c,n=a[1],ltp=[float(x) for x in l],q=a[3],M=int(a[4]),o=a[5].split() if len(a)>5 else [])
PRE={}
for ln in (H/'prerequisites.txt').read_text(encoding='utf-8').splitlines():
  if ln[0]=='#':continue
  c,q,*x=ln.split('|');assert c in rows and c not in PRE,ln
  PRE[c]=(q,x[0] if x else q)
def unclear(q):
  if re.search(r'[\d)] ',q):return True          # operator missing on the site
  while re.search(r'\([^()]*\)',q):q=re.sub(r'\([^()]*\)','X',q)
  return '&' in q and '/' in q                    # and/or mixed at one level
for c,r in rows.items():
  q,x=PRE.get(c,('',''));r['q']='' if q=='?' else q;r['x']='' if q=='?' else x;r['b']=q=='?'
def tree(s):
  t=re.findall(r'[A-Z]{3}\d{3,4}|[()&/,]',s);par='(' in t;i=0
  def level(k):
    nonlocal i
    if k==2:
      if i<len(t) and t[i]=='(':
        i+=1;x=level(0);i+=1;return x
      x=t[i];i+=1;return x
    op='/' if (k==0)==par else '&';xs=[level(k+1)]
    while i<len(t) and t[i]!=')':
      if op=='&' and t[i] in '&,':i+=1
      elif op=='/' and t[i]=='/':i+=1
      elif op=='&' and t[i] not in '/':pass
      else:break
      xs.append(level(k+1))
    return xs[0] if len(xs)==1 else [op]+xs
  return level(0) if t else None
def dep(t,seen):
  if t is None:return 0
  if isinstance(t,str):return 1+(dep(tree(rows[t]['x']),seen+(t,)) if t in rows and t not in seen else 0)
  return (min if t[0]=='/' else max)(dep(x,seen) for x in t[1:])
av=collections.defaultdict(list);OPEN=r'(Special|Selected|Current|Advanced|Emerging) (Topics|Module)|Recent Advances|Current and Emerging'
for r in rows.values():
  r['g']=bool(re.search(OPEN,r['n'])) and r['M']==0
  if not r['g']:av[r['c'][:2]].append(r['M']/3)
num=lambda v:int(v) if v==int(v) else v
out=[]
for c in sorted(rows):
  r=rows[c];l,t,p=r['ltp'];v=av[c[:2]] or [.4];T=tree(r['x'])
  x=dict(c=c,n=r['n'],l=num(l),t=num(t),p=num(p),k=num(l+t+p/2),m=round(sum(v)/len(v) if r['g'] else r['M']/3,2),d=dep(T,(c,)))
  if r['g']:x['g']=1
  if r['q']:x['q']=r['q'];x['e']=T
  if r['b']:x['b']=1
  if r['q'] and unclear(r['q']):x['u']=1
  o=[y for y in r['o'] if y not in r['q']]
  if o:x['o']=o
  out.append(x)
(ROOT/'courses.json').write_text('[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in out)+'\n]\n',encoding='utf-8')
P={}
for ln in (H/'programmes.txt').read_text(encoding='utf-8').splitlines():
  k,n,co,de=ln.split('|')
  ex=lambda s:[z for y in s.split() for z in ([c for c in rows if c.startswith(y[:-1])] if y[-1]=='*' else [y])]
  P[k]=dict(n=n,core=ex(co),de=ex(de))
  miss=[y for y in P[k]['core']+P[k]['de'] if y not in rows]
  if miss:print('MISSING',k,miss)
for k in('CH1','CS1','MT1'):P[k]['n']+=', also dual'
(ROOT/'programmes.json').write_text('{\n'+',\n'.join(json.dumps(k)+':'+json.dumps(v,separators=(',',':')) for k,v in P.items())+'\n}\n',encoding='utf-8')
print(len(out),collections.Counter(r['c'][:2] for r in out));print('levels',collections.Counter(r['c'][3] for r in out),'depth',collections.Counter(r['d'] for r in out))
