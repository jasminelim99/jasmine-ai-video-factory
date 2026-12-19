# Cut + concat the chosen takes (video and voice) and speed them to 1.2x.
# usage: build_base.py cuts.json out_video.mp4 out_voice.wav
import json,sys,subprocess,glob
C=json.load(open(sys.argv[1])); OV,OA=sys.argv[2],sys.argv[3]
S='/home/user/jasmine-ai-video-factory/video-factory/sources/'
GAIN={'9421':-2.1,'9424':1.0,'9425':2.3,'9431':2.4,'9430':2.7,'9432':0.6}  # each take to about -26 LUFS
ids=[];
for p in C['pieces']:
    if p['take'] not in ids: ids.append(p['take'])
args=['ffmpeg','-v','error','-y']
for i in ids: args+=['-i',glob.glob(S+f'*IMG_{i}.*')[0]]
f=[];n=0
for p in C['pieces']:
    k=ids.index(p['take']);a,b=p['a'],p['b'];d=b-a
    f.append(f"[{k}:v]trim={a}:{b},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1[v{n}]")
    f.append(f"[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=mono,volume={GAIN[p['take']]}dB,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.3f}:d=0.012[a{n}]")
    n+=1
f.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[vc][ac]')
T=C['tempo']
f.append(f'[vc]setpts=PTS/{T},fps=30[vo]')
f.append(f'[ac]atempo={T}[ao]')
args+=['-filter_complex',';'.join(f),'-map','[vo]','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-an',OV,'-map','[ao]','-c:a','pcm_s16le',OA]
subprocess.run(args,check=True)
