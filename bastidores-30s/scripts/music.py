from pathlib import Path
import numpy as np,soundfile as sf
r=Path(__file__).resolve().parents[1];sr=48000;dur=30;n=dur*sr;rng=np.random.default_rng(71);bed=np.zeros(n);right=np.zeros(n)
def add(dst,at,v,g=1):
 i=round(at*sr);m=min(len(v),len(dst)-i)
 if i>=0 and m>0:dst[i:i+m]+=v[:m]*g
# Original electronic instrumental: 120 BPM, no voice or external samples.
roots=[65.406,51.913,77.782,58.27]
for k in range(60):
 at=k*.5;t=np.arange(round(.35*sr))/sr;bar=k//4;f=roots[bar%4]
 if k%4 in [0,2]:
  phase=2*np.pi*(48*t+1.6*(1-np.exp(-t*35)));v=np.sin(phase)*np.exp(-t*19);add(bed,at,v,.48);add(right,at,v,.48)
 if k%4 in [1,3]:
  tt=np.arange(round(.18*sr))/sr;noise=rng.normal(0,1,len(tt));noise=np.r_[0,np.diff(noise)];v=noise*.11*np.exp(-tt*35)+.12*np.sin(2*np.pi*180*tt)*np.exp(-tt*28);add(bed,at,v);add(right,at+.003,v)
 for off in [0,.25]:
  tt=np.arange(round(.04*sr))/sr;noise=rng.normal(0,1,len(tt));v=np.r_[0,np.diff(noise)]*np.exp(-tt*110)*(.035 if off==0 else .023);add(bed,at+off,v);add(right,at+off+.002,v)
 tb=np.arange(round(.4*sr))/sr;v=(np.sin(2*np.pi*f*tb)+.15*np.sin(4*np.pi*f*tb))*np.minimum(tb/.01,1)*np.exp(-tb*9);add(bed,at,v,.24);add(right,at,v,.24)
 if k%2==0:
  tp=np.arange(round(.65*sr))/sr;freq=f*4*([1,1.5,1.1875,1.5][k%4]);v=(np.sin(2*np.pi*freq*tp)+.18*np.sin(4*np.pi*freq*tp))*np.minimum(tp/.008,1)*np.exp(-tp*9);add(bed,at,v,.11);add(right,at+.009,v,.1)
# Soft pad fills the space between the beat and the visual cuts.
for at in np.arange(0,30,2):
 t=np.arange(sr*2)/sr;f=roots[int(at//2)%4];v=sum(np.sin(2*np.pi*f*q*t) for q in [2,2.3784,2.9966])/3;env=np.minimum(t/.25,1)*np.minimum((2-t)/.3,1);add(bed,at,v*env,.035);add(right,at,v*env,.035)
t=np.arange(n)/sr;fade=np.minimum(1,t/.04)*np.minimum(1,(30-t)/.38);out=np.stack([bed*fade,right*fade],axis=1);out=np.tanh(out*1.4)*.75
sf.write(r/'public/trilha-original-120bpm.wav',out,sr,subtype='PCM_16')
