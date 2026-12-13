import json, numpy as np, soundfile as sf, sys
from kokoro_onnx import Kokoro
k=Kokoro("kokoro.onnx","voices.bin")
L=["In this town, everyone is born with a light above their head.",
"Everyone... except me.",
"My name is Nia. I am nine. And I have never had one.",
"The brighter your light, the more this town loves you.",
"Leo's is green. Mia's is pink. Mine is... nothing.",
"So the kids call me Lights Out.",
"And at school, nobody sits next to Lights Out.",
"Only Miss Bell is nice to me. She never takes off her big yellow hat.",
"Every night, I ask my window the same thing. Where is mine?",
"Then, on the ninth of December, the storm came.",
"First, the street lamps died.",
"Then Leo's light went out. Then Mia's. Then all forty two of them.",
"The whole school went black.",
"Everybody screamed. Nobody could find the door.",
"And then I felt something warm. Right above my head.",
"My light. Brighter than all forty two put together.",
"Follow Lights Out! Leo yelled.",
"I walked every single kid home that night.",
"In the morning, my light was gone again.",
"But Leo saved me a seat.",
"And Miss Bell finally took off her hat.",
"No light. She winked at me.",
"Some of us only shine when it is dark."]
VO=sys.argv[1] if len(sys.argv)>1 else "af_heart"; SP=float(sys.argv[2]) if len(sys.argv)>2 else 1.12
out=[];t=0.12;sr=24000;buf=[np.zeros(int(t*sr),np.float32)];nw=0;sp=0
for i,s in enumerate(L):
    a,_=k.create(s,voice=VO,speed=SP,lang="en-us"); idx=np.where(np.abs(a)>0.01)[0]; a=a[max(0,idx[0]-400):idx[-1]+900].astype(np.float32)
    d=len(a)/sr; out.append(dict(i=i,text=s,start=round(t,3),dur=round(d,3))); nw+=len(s.split()); sp+=d
    gap=0.22 if i<len(L)-1 else 2.4
    if i in (8,13): gap=0.45
    buf+=[a,np.zeros(int(gap*sr),np.float32)]; t+=d+gap
sf.write("voice.wav",np.concatenate(buf),sr); json.dump(dict(lines=out,total=round(t,3)),open("lines.json","w"),indent=1)
print(nw,"words",round(sp,1),"s speech",round(nw/sp,2),"wps total",round(t,1))
