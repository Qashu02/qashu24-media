import sys,numpy as np,soundfile as sf,sherpa_onnx,glob
m=glob.glob('/home/claude/work/models/*base.en')[0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=glob.glob(m+'/*encoder.int8.onnx')[0],decoder=glob.glob(m+'/*decoder.int8.onnx')[0],tokens=glob.glob(m+'/*tokens.txt')[0])
def f0(x,sr):
    o=[]
    for i in range(0,len(x)-1200,480):
        w=x[i:i+1200]
        if np.sqrt((w**2).mean())<.03: continue
        w=w-w.mean();a=np.correlate(w,w,'full')[1199:];a/=a[0]+1e-9;l=int(sr/400);h=int(sr/65);k=l+np.argmax(a[l:h])
        if a[k]>.5:o.append(sr/k)
    return o
for f in sys.argv[1:]:
    x,sr=sf.read(f);x=x/abs(x).max();p=f0(x,sr);print('==',f,round(len(x)/sr,2),'f0 med',np.median(p).round(),'p90',np.percentile(p,90).round(),'p10',np.percentile(p,10).round())
    h=240;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);s=e>.012;seg=[];i=0
    while i<len(s):
        if s[i]:
            j=i;last=i
            while j<len(s) and j-last<18:
                if s[j]:last=j
                j+=1
            seg.append((i/100,(last+1)/100));i=j
        else:i+=1
    for a,b in seg:
        st=R.create_stream();st.accept_waveform(sr,np.pad(x[int(a*sr):int(b*sr)],(2400,4800)).astype('f4'));R.decode_stream(st);print(a,b,st.result.text)
