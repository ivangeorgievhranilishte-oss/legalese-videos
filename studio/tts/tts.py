import json,numpy as np,soundfile as sf,sys
from kokoro_onnx import Kokoro
k=Kokoro('kokoro.onnx','voices.bin')
L=[("hook","You buy an old piano. Inside, there's twenty thousand dollars in cash. Is it tax-free?"),
("no","In the U.S., no! This is Legalese Translated."),
("true","Something like it really happened. An Ohio couple paid fifteen dollars for a used piano."),
("found","Seven years later, they found over four thousand dollars inside."),
("court","They paid the tax. Then they went to court to get it back. And they lost."),
("rule","The rule still stands. If you find money and get to keep it, it counts as income that year."),
("owner","But get to keep it matters. The real owner may still have a claim."),
("end","So before you spend it, check who owns it. Follow for more tax, translated.")]
out=[];t=0.12;sr=24000;buf=[np.zeros(int(.12*sr))]
for i,s in L:
    a,sr=k.create(s,voice=sys.argv[1],speed=1.08,lang='en-us')
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-600):nz[-1]+1500]
    out.append(dict(id=i,text=s,start=round(t,3),dur=round(len(a)/sr,3)))
    g=.32;buf+= [a,np.zeros(int(g*sr))];t+=len(a)/sr+g
x=np.concatenate(buf);x=x/abs(x).max()*.89
sf.write('voice.wav',x,sr);json.dump(dict(total=len(x)/sr,lines=out),open('lines.json','w'),indent=1)
print(json.dumps(out,indent=0),len(x)/sr)
