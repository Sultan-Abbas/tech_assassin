import sherpa_onnx as s,soundfile as sf,numpy as np,sys
W='models/wt/turbo-';l=sys.argv[1];r=s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language=l,task='transcribe',num_threads=2)
x,_=sf.read('r16.wav',dtype='float32')
for a in range(0,int(len(x)/16000)+1,24):
    y=x[a*16000:(a+25)*16000]
    if len(y)<8000:continue
    y=y/abs(y).max()*.7;t=r.create_stream();t.accept_waveform(16000,np.pad(y,5000));r.decode_stream(t);print(l,a,t.result.text,flush=True)
