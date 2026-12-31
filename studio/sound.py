"""python3 sound.py shorts/NAME.json: mixes speech, music and the cues listed there ([kind,line,word]) into public/raw.wav"""
import json,sys,os,numpy as np,soundfile as sf
spec=json.load(open(sys.argv[1]));name=os.path.basename(sys.argv[1])[:-5]
d=json.load(open(f'src/lines-{name}.json'));sr=24000;v,_=sf.read('public/speech.wav');N=int((d['total']+.9)*sr);x=np.zeros(N);x[:len(v)]=v
rng=np.random.default_rng(1);m=np.zeros(N+2*sr)
def note(t,f,g,dec,h=.25):
    n=int(dec*3*sr);q=np.arange(n)/sr;w=(np.sin(2*np.pi*f*q)+h*np.sin(4*np.pi*f*q))*np.exp(-q/dec)*g;k=min(120,n);w[:k]*=np.linspace(0,1,k);i=int(t*sr);e=min(len(m),i+n)
    if i<len(m): m[i:e]+=w[:e-i]
beat=60/112;ch=[(130.8,[261.6,329.6,392]),(110,[220,261.6,329.6]),(87.3,[174.6,220,261.6]),(98,[196,246.9,293.7])]
t=0;b=0
while t<N/sr:
    r0,c0=ch[(b//4)%4]
    if b%2==0:note(t,r0,.055,.28)
    else:
        for f in c0:note(t,f,.018,.12)
    note(t+beat/2,c0[(b*2+1)%3]*2,.012,.1);t+=beat;b+=1
def wt(i,n):
    l=d['lines'][i];w=[len(x)+1.6+(5 if x[-1] in '.,?!' and x!='U.S.,' else 0) for x in l['text'].split()];return l['start']+sum(w[:n])/sum(w)*l['dur']
def thud(t):
    n=int(.35*sr);q=np.arange(n)/sr;i=int(t*sr);m[i:i+n]+=.5*np.sin(2*np.pi*(85-60*q)*q)*np.exp(-q/.07)+.12*rng.standard_normal(n)*np.exp(-q/.02)
def ding(t):note(t,880,.05,.05);note(t+.05,1320,.04,.05)
def coins(t):
    for k in range(8):note(t+k*.09,1200+k*110,.03,.04)
def chord(t):
    for k,f in enumerate([392,494,587,784]):note(t+k*.07,f,.09,.35)
for kind,i,n in spec['cues']:globals()[kind](max(.03,wt(i,n)))
y=x+m[:N];y=y/abs(y).max()*.94;y[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr));sf.write('public/raw.wav',y,sr)
