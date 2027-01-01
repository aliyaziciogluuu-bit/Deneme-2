import soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
x,q=sf.read('ses.wav');x=resample_poly(x.mean(1),160,441).astype('float32')
for s in WhisperModel('small',compute_type='int8').transcribe(x,language='tr')[0]: print(round(s.start,1),round(s.end,1),s.text)
