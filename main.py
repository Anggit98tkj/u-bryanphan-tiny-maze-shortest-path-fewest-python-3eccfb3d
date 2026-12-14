import os
e=os.getenv;i=e('MAKEFUN_INPUT_DIR','/input');o=e('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(i)[0];L=open(i+'/'+n,'rb').read().split();a='';p=1
while L[p:]:
 r,c=map(int,L[p:p+2]);w=c+1;g=b'#'+b'#'.join(L[p+2:(p:=p+r+2)])+b'#'*w;t=g.index(69);f=v={g.index(83)};d=0
 while f and t not in f:d+=1;f={y for x in f for y in(x-1,x+1,x-w,x+w)if g[y]>35}-v;v|=f
 a+=f'{d if f else-1}\n'
open(o+'/'+n[:-2]+'out','w').write(a)