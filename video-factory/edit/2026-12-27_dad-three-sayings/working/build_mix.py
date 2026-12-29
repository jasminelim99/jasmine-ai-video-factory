# Audio for the dad three-sayings Reel: voice cuts + tempo, Day N opening hit (h01), one 11_transition, her bgm at -15 dB.
import json,subprocess,sys
C=json.load(open(sys.argv[1])); OUT=sys.argv[2]; BGM_DB=float(sys.argv[3]) if len(sys.argv)>3 else -15; HIT='0' if 'nohit' in sys.argv[4:] else '26dB'  # nohit: no opening sound (Jasmine, dad v8)
SRC='../../../sources/2026-12-29_voiceover-dad-three-sayings.m4a'
BGM='../../2026-12-17_home-with-dad/working/audio/bgm_from-jasmine_2026-12-18.m4a'
SFX='../../../assets/sfx/'
K,T,L=C['keep'],C['tempo'],C['lead']
def O(t):
    acc=0
    for a,b in K:
        if t<a: return acc/T
        if t<=b: return (acc+t-a)/T
        acc+=b-a
    return acc/T
VEND=O(C['src_end']); END=L+VEND+0.9
fl=L+O(C['flash_src'][0])-0.36  # 11_transition peaks at 0.36 s: peak on the cut
f=''.join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];" for i,(a,b) in enumerate(K))
f+=''.join(f"[s{i}]" for i in range(len(K)))+f"concat=n={len(K)}:v=0:a=1,atempo={T},highpass=f=80,afftdn,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,adelay={int(L*1000)}:all=1[v];"
f+=f"[1:a]atrim=0:1.8,acompressor=threshold=-30dB:ratio=6:attack=1:release=250:makeup=1,volume={HIT},afade=t=out:st=0.55:d=0.8,aresample=48000,adelay=60:all=1[h4];[2:a]volume=0,atrim=0:0.1,aresample=48000[h2];"  # Day N opening hit (h01), as loud as her voice
f+=f"[3:a]atrim=0:1.1,afade=t=out:st=0.6:d=0.5,volume=4dB,aresample=48000,adelay={int(fl*1000)}:all=1[tr];"
f+=f"[4:a]aloop=loop=-1:size=2e9,atrim=0:{END:.2f},asetpts=PTS-STARTPTS,volume={BGM_DB}dB,afade=t=in:d=0.8,afade=t=out:st={END-1.9:.2f}:d=1.9,aresample=48000[m];"
f+="[v][h4][h2][tr][m]amix=inputs=5:normalize=0:duration=longest,atrim=0:%.2f,alimiter=limit=0.9:level=disabled[o]"%END
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-i',SFX+'hook/h01.wav','-i',SFX+'hook/h02.wav','-i',SFX+'day-n/11_transition.wav','-stream_loop','-1','-i',BGM,'-filter_complex',f,'-map','[o]','-ac','2','-ar','48000',OUT],check=True)
print('END',round(END,2),'transition at',round(fl,2))
