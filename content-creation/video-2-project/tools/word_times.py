import sherpa_onnx as s,soundfile as sf,numpy as np,sys
from scipy.signal import resample_poly
r=s.OfflineRecognizer.from_omnilingual_asr_ctc(model='models/om/model.int8.onnx',tokens='models/om/tokens.txt',num_threads=3)
for d,P in (('./',__import__('json').load(open('seg.json'))),):
    x,_=sf.read(d+'r16.wav',dtype='float32')
    for a,b in P:
        y=x[int(a*16000):int(b*16000)];y=y/abs(y).max()*.7;t=r.create_stream();t.accept_waveform(16000,y);r.decode_stream(t);q=t.result
        print(d,a,b,q.text,'\n    ',' '.join(f'{c}{a+z:.2f}' for c,z in zip(q.tokens,q.timestamps))[:420],flush=True)
