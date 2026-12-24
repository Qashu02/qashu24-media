import sys,numpy as np,soundfile as sf,sherpa_onnx,glob
m=glob.glob('/home/claude/work/models/*base.en')[0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=glob.glob(m+'/*encoder.int8.onnx')[0],decoder=glob.glob(m+'/*decoder.int8.onnx')[0],tokens=glob.glob(m+'/*tokens.txt')[0])
f=sys.argv[1];x,sr=sf.read(f)
for r in sys.argv[2:]:
    a,b=map(float,r.split('-'));y=x[int(a*sr):int(b*sr)];y=y/abs(y).max()*.8;s=R.create_stream();s.accept_waveform(sr,np.pad(y,(4800,12000)).astype('f4'));R.decode_stream(s);print(r,round(float(np.sqrt((y**2).mean())),3),s.result.text)
