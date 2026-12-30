# v415 반복 이음매 만들기(PIXEL DASH에 씀): 곡 뒤쪽에서 처음과 박자가 같은 곳을 찾아 LP_FILES의 loop:[초,초]로. 다른 곡은 S와 D0(대략 반복 길이)를 바꾸고, 나온 /tmp/pixel.wav로 make_bgm.sh
import numpy as np,subprocess
from scipy import signal
sr=44100;S='/mnt/user-data/uploads/9c6480e9-Pixel_Dash.m4a'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',S,'-af','pan=mono|c0=.5*c0+.5*c1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
hop=64
def flux(y):
    f,t,Z=signal.stft(y,sr,nperseg=1024,noverlap=1024-hop);M=np.log1p(60*np.abs(Z));o=np.maximum(0,np.diff(M,axis=1));return o
A=flux(x[:int(7*sr)]);n=A.shape[1];D0=102.04;r=[]
for d in np.arange(-0.12,.12,hop/sr):
    i=int((D0+d)*sr);B=flux(x[i:i+int(7*sr)]);m=min(n,B.shape[1]);r.append(((A[:,:m]*B[:,:m]).sum()/np.sqrt((A[:,:m]**2).sum()*(B[:,:m]**2).sum()),i))
r.sort(reverse=True);print('맞춤',r[:3]);D=r[0][1]
a0=x[int(.6*sr):int(5*sr)];c=signal.correlate(x[D+int(.6*sr)-600:D+int(5*sr)+600],a0,'valid');k=int(np.argmax(c))-600;nc=c.max()/np.sqrt((a0**2).sum()*(x[D+int(.6*sr):D+int(5*sr)]**2).sum());print('파형 맞춤',k,nc)
if nc>.35:D+=k
print('반복 길이',D/sr)
# 이음매: 2~3초 사이에서 가장 조용한 순간
e=np.convolve(x**2,np.ones(900)/900,'same')+np.concatenate([np.convolve(x**2,np.ones(900)/900,'same')[D:],np.full(D,9.)])
a=int(1.9*sr)+int(np.argmin(e[int(1.9*sr):int(3*sr)]));b=a+D;st=int(.085*sr);L=int(.03*sr)
y=x.copy();w=np.linspace(0,1,L);y[b-L:b]=x[b-L:b]*np.cos(w*np.pi/2)+x[a-L:a]*np.sin(w*np.pi/2)
y[b:b+int(1.2*sr)]=x[a:a+int(1.2*sr)]
y=y[st:b+int(1.0*sr)];a-=st;b-=st;print('loop',a/sr,b/sr,len(y)/sr)
y.astype(np.float32).tofile('/tmp/y.f32');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','/tmp/y.f32','/tmp/pixel.wav'])
