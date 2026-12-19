#!/bin/bash
# usage: build_mix.sh voice_raw.wav out_mix.wav   (Day N F9 audio: voice chain, her Day 5 music looped, SFX)
set -e
VR=$1; OUT=$2; A=/home/user/jasmine-ai-video-factory/video-factory/assets
M=$A/music/2026-12-15_day-5-bgm_from-jasmine.mov; S=$A/sfx/day-n
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $VR)
ffmpeg -v error -y -i $VR -af "highpass=f=80,afftdn=nr=10:nf=-40,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -ac 2 /tmp/claude-0/s/674802076030/scratchpad/d6/voice.wav
FO=$(python3 -c "print($D-1.3)")
ffmpeg -v error -y -i /tmp/claude-0/s/674802076030/scratchpad/d6/voice.wav -i $M -i $M \
 -i $S/06_typing.wav -i $S/07_bo-keypoint.wav -i $S/10_mouse-click.wav -i $S/13_list-click-a.wav -i $S/08_ding-keypoint.wav -filter_complex "
[1:a]aresample=48000[m1];[2:a]aresample=48000[m2];[m1][m2]acrossfade=d=1.0[mus0];
[mus0]atrim=0:$D,volume=0.55,afade=t=out:st=$FO:d=1.3[mus];
[3:a]atrim=0:0.85,afade=t=out:st=0.6:d=0.25,volume=-3dB[ty];
[4:a]volume=0dB,adelay=4120|4120[bo];
[5:a]volume=-2dB,adelay=9220|9220[mc];
[6:a]asplit=8[l0][l1][l2][l3][l4][l5][l6][l7];
[l0]volume=-4dB,adelay=11250|11250[c0];[l1]volume=-4dB,adelay=11870|11870[c1];[l2]volume=-4dB,adelay=12490|12490[c2];[l3]volume=-4dB,adelay=13110|13110[c3];
[l4]adelay=26840|26840[j0];[l5]adelay=27860|27860[j1];[l6]adelay=29520|29520[j2];[l7]adelay=31550|31550[j3];
[7:a]volume=4dB,adelay=35450|35450[dg];
[0:a][mus][ty][bo][mc][c0][c1][c2][c3][j0][j1][j2][j3][dg]amix=inputs=14:normalize=0:duration=first,atrim=0:$D,volume=-0.6dB,alimiter=limit=0.8:level=false[o]" -map "[o]" -ar 48000 $OUT
ffmpeg -nostats -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
