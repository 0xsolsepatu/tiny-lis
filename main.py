from bisect import bisect_left as B
import os
g=os.listdir('/input')[0];t,*a=map(int,open('/input/'+g).read().split());r=[];i=0
while t:
 t-=1;n=a[i];i+=1;d=[]
 for x in a[i:i+n]:d[(j:=B(d,x)):j+1]=[x]
 i+=n;r.append(str(len(d)))
open('/output/'+g[:-2]+'out','w').write('\n'.join(r)+'\n')
