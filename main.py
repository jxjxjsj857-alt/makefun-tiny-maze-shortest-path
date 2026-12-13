import os
i,=os.listdir('/input');a=iter(open('/input/'+i).read().split());n=lambda:int(next(a));o=''
for _ in[0]*n():
 R,w=n(),n()+1;g='#'*w+'#'.join(next(a)for _ in[0]*R)+'#'*w;s=g.find('S');d={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=f'{d.get(g.find("E"),-1)}\n'
open('/output/'+i[:-2]+'out','w').write(o)