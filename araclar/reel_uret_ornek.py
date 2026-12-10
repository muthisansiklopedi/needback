import wave, re, math, numpy as np, json
from piper import PiperVoice
from piper.config import SynthesisConfig
voice=PiperVoice.load("piper/tr_TR-dfki-medium.onnx"); SR=voice.config.sample_rate
cfg=SynthesisConfig(length_scale=1.02,noise_scale=0.6,noise_w_scale=0.7)
lines=[
 "Arkadaşınla bir üründen konuştun.",
 "Ertesi gün reklamı karşına çıktı.",
 "Telefonun seni mi dinliyor?",
 "Gerçek şu: çoğu zaman mikrofonunla dinlemiyor.",
 "Ama durum daha da ürkütücü.",
 "Uygulamalar nerede olduğunu, neyi tıkladığını topluyor.",
 "Konuşmana gerek yok; zaten seni tahmin ediyorlar.",
 "Bazı uygulamalar gerçekten mikrofon izni ister.",
 "İzni verdiysen, teknik olarak dinleyebilirler.",
 "Hemen yap: ayarlardan mikrofon ve konum izinlerini kıs.",
 "İhtiyacı olmayan uygulamadan izni çek.",
 "Takip edilmek istemiyorsan, izinleri sen yönet.",
 "Takipte kal. Mazgal.",
]
def tts(t):
    ch=[np.frombuffer(c.audio_int16_bytes,dtype=np.int16) for c in voice.synthesize(t,syn_config=cfg)]
    return np.concatenate(ch) if ch else np.zeros(0,np.int16)
def sil(s): return np.zeros(int(SR*s),np.int16)
au=[sil(0.3)]; t=0.3; cues=[]
for l in lines:
    a=tts(l); d=len(a)/SR; cues.append((t,t+d,l)); au.append(a); au.append(sil(0.28)); t+=d+0.28
with wave.open("reel_ses.wav","wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(au).tobytes())
def at(s):
    cs=int(round(s*100)); h,cs=divmod(cs,360000); m,cs=divmod(cs,6000); se,cs=divmod(cs,100); return f"{h:d}:{m:02d}:{se:02d}.{cs:02d}"
def wrap(t,n=22):
    w=t.split(); out=[]; cur=[]
    for x in w:
        if cur and len(' '.join(cur+[x]))>n: out.append(' '.join(cur)); cur=[]
        cur.append(x)
    if cur: out.append(' '.join(cur))
    return '\\N'.join(out[:3])
head=('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n'
 '[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
 'Style: Cap,DejaVu Sans,74,&H00FFFFFF,&H000000FF,&H00141917,&H64000000,-1,0,0,0,100,100,0,0,1,5,2,5,70,70,0,0\n'
 'Style: Hook,DejaVu Sans,86,&H004784E9,&H000000FF,&H00141917,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,5,70,70,0,0\n\n'
 '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
L=[head]
for i,(a,b,t) in enumerate(cues):
    st='Hook' if i==2 else 'Cap'
    L.append(f"Dialogue: 0,{at(a)},{at(b)},{st},,0,0,0,,{{\\fad(150,150)}}{wrap(t)}")
open("reel.ass","w",encoding="utf-8").write('\n'.join(L)+'\n')
print("dur",round(t,1))
