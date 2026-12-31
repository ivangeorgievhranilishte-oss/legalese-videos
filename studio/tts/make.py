"""python3 tts/make.py shorts/NAME.json MODELDIR [voice] -> public/speech.wav + src/lines-NAME.json"""
import json,sys,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
p,md=sys.argv[1:3];voice=sys.argv[3] if len(sys.argv)>3 else 'am_michael'
name=os.path.basename(p)[:-5];k=Kokoro(f'{md}/kokoro.onnx',f'{md}/voices.bin')
out=[];sr=24000;t=.12;buf=[np.zeros(int(.12*sr))];g=.3
for i,s in json.load(open(p))['lines']:
    a,sr=k.create(s,voice=voice,speed=1.08,lang='en-us')
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
    out.append(dict(id=i,text=s,start=round(t,3),dur=round(len(a)/sr,3)))
    buf+=[a,np.zeros(int(g*sr))];t+=len(a)/sr+g
x=np.concatenate(buf);x=x/abs(x).max()*.89
sf.write('public/speech.wav',x,sr);json.dump(dict(total=len(x)/sr,lines=out),open(f'src/lines-{name}.json','w'),indent=1)
for o in out:print(o['start'],o['dur'],o['text'])
print(len(x)/sr)
