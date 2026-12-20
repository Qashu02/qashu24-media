import soundfile as sf,sherpa_onnx,sys,glob,os
d=[x for x in glob.glob('/home/claude/work/**/base.en-encoder.int8.onnx',recursive=True)][0].rsplit('/',1)[0]+'/'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"base.en-encoder.int8.onnx",decoder=d+"base.en-decoder.int8.onnx",tokens=d+"base.en-tokens.txt",num_threads=2)
y,s=sf.read(sys.argv[1],dtype='float32');y=y.mean(1) if y.ndim>1 else y
for a,b in((0,10.1),(10.1,17.2),(17.2,22.3),(22.3,31.7),(31.7,43.4)):
    q=r.create_stream();q.accept_waveform(s,y[int(a*s):int(b*s)]);r.decode_stream(q);print(a,q.result.text)
