from bisect import*
import os
f=os.listdir('/input')[0]
t,*a=map(int,open('/input/'+f).read().split())
s=''
i=0
while t:
 t-=1;n=a[i];i+=1;d=[]
 for x in a[i:i+n]:d[(j:=bisect_left(d,x)):j+1]=[x]
 i+=n;s+=f'{len(d)}\n'
open('/output/'+f[:-2]+'out','w').write(s)
