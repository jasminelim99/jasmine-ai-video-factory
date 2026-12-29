# Audio for the dad three-sayings Reel, Part G: voice cuts + 1.1x, h04 噔 + h02 heartbeat lead-in, one 11_transition, her bgm at -15 dB.
import json,subprocess,sys
C=json.load(open(sys.argv[1])); OUT=sys.argv[2]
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
fl=L+O(C['flash_src'][0])-0.32
f=''.join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[s{i}];" for i,(a,b) in enumerate(K))
f+=''.join(f"[s{i}]" for i in range(len(K)))+f"concat=n={len(K)}:v=0:a=1,atempo={T},highpass=f=80,afftdn,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,adelay={int(L*1000)}:all=1[v];"
f+=f"[1:a]volume=-12dB,aresample=48000[h4];[2:a]volume=-9dB,afade=t=out:st=1.9:d=0.8,atrim=0:2.7,aresample=48000[h2];"
f+=f"[3:a]volume=6dB,aresample=48000,adelay={int(fl*1000)}:all=1[tr];"
f+=f"[4:a]aloop=loop=-1:size=2e9,atrim=0:{END:.2f},asetpts=PTS-STARTPTS,volume=-15dB,afade=t=in:d=0.8,afade=t=out:st={END-1.9:.2f}:d=1.9,aresample=48000[m];"
f+="[v][h4][h2][tr][m]amix=inputs=5:normalize=0:duration=longest,atrim=0:%.2f,alimiter=limit=0.9:level=disabled[o]"%END
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-i',SFX+'hook/h04.wav','-i',SFX+'hook/h02.wav','-i',SFX+'day-n/11_transition.wav','-stream_loop','-1','-i',BGM,'-filter_complex',f,'-map','[o]','-ac','2','-ar','48000',OUT],check=True)
print('END',round(END,2),'transition at',round(fl,2))
