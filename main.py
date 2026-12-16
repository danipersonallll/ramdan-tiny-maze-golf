import os
n=os.listdir('/input')[0];L=open('/input/'+n).read().splitlines();os.makedirs('/output',exist_ok=1)
i=1;o=[]
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());i+=1;g=L[i:i+R];i+=R
 s=[(r,c)for r in range(R)for c in range(C)if g[r][c]=='S'][0];d={s:0};q=[s]
 for r,c in q:
  for x,y in(r+1,c),(r-1,c),(r,c+1),(r,c-1):
   if 0<=x<R and 0<=y<C and g[x][y]!='#'and(x,y)not in d:d[x,y]=d[r,c]+1;q+=[(x,y)]
 o+=[str(min([v for k,v in d.items()if g[k[0]][k[1]]=='E']or[-1]))]
open('/output/'+n[:-2]+'out','w').write('\n'.join(o))
