# Storyteller narration: a spoken script that goes beyond the on-screen text, one natural clause per card.
# LOCKED voice: af_bella, speed 1.04 (owner, 11 Dec 2026). Normally run via tools/build_story_reel.py.
# usage: voiceover_mix.py voice speed music.wav out.wav narration.json   (narration: [[card_index, text, extra_delay], ...]; extra_delay -1 = follow the previous line on the same card)
import sys, json, numpy as np, soundfile as sf, scipy.signal as ss
from kokoro_onnx import Kokoro
import os
D=os.path.expanduser('~/.cache/lumerious/kokoro/')   # filled by tools/setup_voice.sh
voice,speed,mus,out,scr=sys.argv[1],float(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]
k=Kokoro(D+'onnx/model.onnx',D+'voices.npz'); SR=44100
script=json.load(open(scr)); B=0.9; card=[0,4*B,8*B,12*B,16*B,22*B]
m,msr=sf.read(mus); vo=np.zeros(len(m)); rng=np.random.default_rng(5)
def gen(txt,sp):
    a,sr=k.create(txt,voice=voice,speed=sp,lang='en-us'); a=ss.resample_poly(a,147,80)
    idx=np.where(np.abs(a)>0.008)[0]; return a[max(0,idx[0]-1500):idx[-1]+3000]
def breath(d=0.3,g=0.009):
    t=np.arange(int(d*SR))/SR; x=ss.sosfilt(ss.butter(2,[600,2600],'band',fs=SR,output='sos'),rng.standard_normal(len(t)))
    return x*np.sin(np.pi*t/d)**2*g
prev=0
for c,txt,extra in script:
    seg=gen(txt,speed)
    st=max(card[c]+(0.45 if c==0 else 0.2)+extra, prev+0.35) if extra>=0 else prev+0.45
    st+=rng.uniform(-0.03,0.03)
    if st-prev>0.6: b=breath(); bs=int((st-0.38)*SR); vo[bs:bs+len(b)]+=b
    s=int(st*SR); vo[s:s+len(seg)]+=seg[:max(0,len(vo)-s)]; prev=st+len(seg)/SR
    print(f'card{c+1} {st:5.2f}-{prev:5.2f}  {txt}')
print('ends',round(prev,2),'of',round(len(m)/SR,2))
vo=ss.sosfilt(ss.butter(2,80,'high',fs=SR,output='sos'),vo)
vo=vo+0.18*ss.sosfilt(ss.butter(2,[140,350],'band',fs=SR,output='sos'),vo)
vo=vo-0.25*ss.sosfilt(ss.butter(2,[5500,8500],'band',fs=SR,output='sos'),vo)
vo=ss.sosfilt(ss.butter(2,11000,'low',fs=SR,output='sos'),vo)
L=int(0.5*SR); tt=np.arange(L)/SR; ir=rng.standard_normal(L)*np.exp(-tt*14)
ir=ss.sosfilt(ss.butter(1,4000,'low',fs=SR,output='sos'),ir); ir/=np.sqrt((ir**2).sum())*7
vo=vo+ss.fftconvolve(vo,ir)[:len(vo)]; vo=vo/np.abs(vo).max()*0.6
vo+=ss.sosfilt(ss.butter(1,[100,5000],'band',fs=SR,output='sos'),rng.standard_normal(len(vo)))*0.0012
venv=np.sqrt(ss.sosfilt(ss.butter(1,2.5,'low',fs=SR,output='sos'),vo**2)); duck=1-0.4*np.clip(venv/0.05,0,1)
mix=m*duck[:,None]*0.55+vo[:,None]; mix/=max(1,np.abs(mix).max()/0.95); sf.write(out,mix,SR)
