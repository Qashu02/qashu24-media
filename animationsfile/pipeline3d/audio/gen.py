import sys, os, numpy as np, wave
sys.path.insert(0,'/root/.claude/skills/synced/89ce6567-b187-475e-b266-98447e849d88_0fd65b6b-ccea-4faa-b3bf-597ea06fc309/cel-threejs-creator/scripts')
import narrate, sherpa_onnx
os.environ['SANDBOX_SHERPA_ONNX_WHISPER_FILES']='0'
tts=narrate.make_tts('/home/claude/skillwork/models')
p,psr=narrate.read_wav('prompt5.wav'); pt=open('prompt5.txt').read().strip()
d='/home/claude/skillwork/sherpa-onnx-whisper-tiny.en/'
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'tiny.en-encoder.onnx',decoder=d+'tiny.en-decoder.onnx',tokens=d+'tiny.en-tokens.txt',language='en',task='transcribe',tail_paddings=1000)
lines=[l.strip() for l in open('script.txt') if l.strip()]
only=[int(x) for x in sys.argv[1:]] or range(len(lines))
for i in only:
    l=lines[i]; sp=0.98
    g=tts.generate(l,pt,p.tolist(),psr,speed=sp,num_steps=16)
    y=np.asarray(g.samples,np.float32); y=y/(np.sqrt((y**2).mean())+1e-9)*0.08
    narrate.write_wav(f'vo/{i:02d}.wav',y,g.sample_rate)
    y16=np.interp(np.arange(0,len(y),1.5),np.arange(len(y)),y).astype(np.float32)
    st=rec.create_stream();st.accept_waveform(16000,np.concatenate([y16*0.6,np.zeros(16000,np.float32)]));rec.decode_stream(st)
    print(i, round(len(y)/g.sample_rate,2),'|',l,'|',st.result.text, flush=True)
