import sherpa_onnx,pickle,glob,sys,cv2,numpy as np
from scipy.signal import resample_poly
import os
B=os.environ.get('KOKORO','/home/claude/tts')+'/sherpa-onnx-whisper-base/base-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=B+'encoder.int8.onnx',decoder=B+'decoder.int8.onnx',tokens=B+'tokens.txt',language='es',num_threads=2)
for f in sorted(glob.glob(f'salida/{sys.argv[1]}-*.pkl')):
    S,a,ini=pickle.load(open(f,'rb'));print('##',f);o=''
    for k in range(len(S)):
        x=a[int(ini[k]*22050):int(ini[k+1]*22050)]
        if S[k][0]=='c':continue
        s=r.create_stream();s.accept_waveform(16000,resample_poly(x,320,441).astype(np.float32));r.decode_stream(s);o+=S[k][0]+':'+s.result.text.strip()+' | '
    print(o)
