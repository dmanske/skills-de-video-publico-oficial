import sys,subprocess,struct,math
def env(f):
    b=subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-map','0:a','-ac','1','-ar','8000','-f','s16le','-'],capture_output=True).stdout
    n=len(b)//2; s=struct.unpack('<%dh'%n,b); w=80
    return [math.sqrt(sum(x*x for x in s[i:i+w])/w) for i in range(0,n-w,w)]
v,a=env(sys.argv[1]),env(sys.argv[2])
mv,ma=sum(v)/len(v),sum(a)/len(a); v=[y-mv for y in v]; a=[y-ma for y in a]
best=max(((sum(a[i]*v[i+lag] for i in range(len(a)) if 0<=i+lag<len(v)),lag) for lag in range(-80,81)))
print(sys.argv[1],'atraso: %+.2f s'%(best[1]/100))
