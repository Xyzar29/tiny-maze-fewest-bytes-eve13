import os
f=os.listdir('/input')[0]
a=open('/input/'+f).read().split()[::-1];p=a.pop;p()
t=open('/output/'+f[:-2]+'out','w').write
while a:
 r=int(p());c=int(p());g='#'*-~(w:=c+2)+'##'.join(p()for _ in[0]*r)+'#'*-~w;e=g.index('E');q=v={g.index('S')};d=0
 while q and e not in q:q={n for x in q for n in(x-1,x+1,x-w,x+w)if g[n]!='#'}-v;v|=q;d+=1
 t(f'{(d,-1)[not q]}\n')
