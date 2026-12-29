import numpy as np,soundfile as sf,json
from scipy.ndimage import uniform_filter1d as uf
from scipy.signal import butter,sosfilt
import os
def music():return sf.read('audio/music.wav')[0] if os.path.exists('audio/music.wav') else np.zeros((180*48000,2))   # no file means no music
SR=48000;x=music();M=json.load(open('mark.json'));D=json.load(open('ev.json'))['dur'];N=int(D*SR);y=np.zeros((N,2))
def lay(src,a,b,fi,fo):
    i,j,k=int(a*SR),min(N,int(b*SR)),int(src*SR);z=x[k:k+j-i].copy();n=len(z);t=np.arange(n)/SR;z*=(np.clip(t/fi,0,1)*np.clip((n/SR-t)/fo,0,1))[:,None];y[i:i+n]+=z
lay(0.0,0,min(M['JK'],M['WOW']),.05,.05)
lay(M['SL'],M['A3']+.4,M['A4'],.5,.08)
off=109.65-M['A12'];lay(M['A5']+off,M['A5'],D,.9,.9)              # its last climax lands on the logo
e=np.sqrt(np.maximum(0,uf((y**2).mean(1),SR*3,mode='constant')))+1e-6;act=e>.02;g=np.where(act,(np.median(e[act])/np.maximum(e,.02))**.5,1);y*=uf(g,SR)[:,None]
t=np.arange(N)/SR;dip=1-.6*np.clip((t-M['A9'])/.2,0,1)*np.clip((M['BUZZ']+1.3-t)/.3,0,1);y*=dip[:,None]                       # room for the ding
y=sosfilt(butter(2,60,'hp',fs=SR,output='sos'),y,axis=0);y/=np.sqrt((y[np.abs(y).max(1)>1e-3]**2).mean());np.save('sky.npy',y)
