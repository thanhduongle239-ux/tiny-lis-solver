from bisect import*
import os
n=os.listdir('/input')[0]
i=map(int,open('/input/'+n).read().split())
w=open('/output/'+n[:-2]+'out','w')
for _ in[0]*next(i):
 d=[]
 for _ in[0]*next(i):
  j=bisect_left(d,x:=next(i));d[j:j+1]=x,
 print(len(d),file=w)