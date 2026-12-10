import os,bisect as b
I='/input/'
f=os.listdir(I)[0]
i=map(int,open(I+f).read().split());n=next;w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*n(i):
 t=[]
 for _ in[0]*n(i):j=b.bisect_left(t,x:=n(i));t[j:j+1]=x,
 print(len(t),file=w)