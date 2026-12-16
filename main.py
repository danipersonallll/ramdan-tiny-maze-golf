import os
n=os.listdir('/input')[0];L=open('/input/'+n).read().splitlines();os.makedirs('/output',exist_ok=1)
i=1;o=''
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());i+=1;g=L[i:i+R];i+=R
 f=''.join(g);s=divmod(f.index('S'),C);e=divmod(f.index('E'),C);d={s:0};q=[s]
 for r,c in q:
  for x,y in(r+1,c),(r-1,c),(r,c+1),(r,c-1):
   if 0<=x<R and 0<=y<C and g[x][y]!='#'and(x,y)not in d:d[x,y]=d[r,c]+1;q+=[(x,y)]
 o+=str(d.get(e,-1))+'\n'
open('/output/'+n[:-2]+'out','w').write(o[:-1])
