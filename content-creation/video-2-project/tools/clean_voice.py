import sherpa_onnx as s,soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
c=s.OfflineSpeechDenoiserConfig(model=s.OfflineSpeechDenoiserModelConfig(dpdfnet=s.OfflineSpeechDenoiserDpdfNetModelConfig(model='models/dpdfnet2_48khz_hr.onnx'),num_threads=2))
D=s.OfflineSpeechDenoiser(c)
for d,o in (('./','a'),):
    x,sr=sf.read(d+'a.wav',dtype='float32');q=D.run(x,sr);y=np.array(q.samples,'f4');print(o,sr,q.sample_rate,len(x),len(y))
    y=y[:len(x)];sf.write(o+'_dn.wav',y,q.sample_rate)
    f=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);n=len(y)//4800;ex=np.array([f(x[i*4800:i*4800+4800]) for i in range(n)]);ey=np.array([f(y[i*4800:i*4800+4800]) for i in range(n)])
    for p in(10,25,40,75,95):print(' pct',p,'before',round(np.percentile(ex,p),1),'after',round(np.percentile(ey,p),1))
