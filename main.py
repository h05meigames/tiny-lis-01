import os,sys
from bisect import bisect_left as B
a=sys.argv
i=a[1]if len(a)>1 else'/input/'+os.listdir('/input')[0]
o=a[2]if len(a)>2 else'/output/'+i.split('/')[-1][:-3]+'.out'
v=list(map(int,open(i).read().split()))
t=v[0];p=1;r=[]
for _ in range(t):
 n=v[p];p+=1;s=[]
 for x in v[p:p+n]:
  j=B(s,x)
  if j==len(s):s.append(x)
  else:s[j]=x
 p+=n;r.append(str(len(s)))
os.makedirs(os.path.dirname(o)or'.',exist_ok=True)
open(o,'w').write('\n'.join(r)+'\n')
