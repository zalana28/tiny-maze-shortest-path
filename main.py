import os
f,=os.listdir('/input')
h=open('/output/'+f[:-2]+'out','w')
s=open('/input/'+f).read().split()
i=1
while s[i:]:
 r,c=map(int,s[i:i+2]);i+=2;c+=1;g=list('#'*c+'#'.join(s[i:i+r])+'#'*c);i+=r;q={g.index('S')};e=g.index('E');d=0
 while q and e not in q:
  for p in q:g[p]='#'
  q={p+x for p in q for x in(1,-1,c,-c)if g[p+x]!='#'};d+=1
 print(q and d or-1,file=h)