import sys,glob,os
from faster_whisper import WhisperModel
from konus import K,SOZ
import soundfile as sf
from scipy.signal import resample_poly
def oku(p):
    x,q=sf.read(p,dtype='float32');x=x if x.ndim==1 else x.mean(1);import numpy as np;y=resample_poly(x,16000,q);return np.concatenate([np.zeros(6400),y/abs(y).max()*.6,np.zeros(9600)]).astype('float32')
m=WhisperModel('small',compute_type='int8',cpu_threads=4)
for i,(ad,s) in enumerate(SOZ):
    for ek in('',): print(i,ad,ek or 'ayarlı','|',s,'->',' '.join(x.text.strip() for x in m.transcribe(oku(f'{K}{i}_{ad}{ek}.wav'),language='tr',beam_size=5,condition_on_previous_text=False)[0]))
