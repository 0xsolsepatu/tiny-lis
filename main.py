from bisect import*
import os
g=os.listdir('/input')[0];t,*a=map(int,open('/input/'+g).read().split());s='';i=0
while t:
 t-=1;n=a[i];i+=1;d=[]
 for x in a[i:i+n]:d[(j:=bisect_left(d,x)):j+1]=[x]
 i+=n;s+=str(len(d))+'\n'
open('/output/'+g[:-2]+'out','w').write(s)
