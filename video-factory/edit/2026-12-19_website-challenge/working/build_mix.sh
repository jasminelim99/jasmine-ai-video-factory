#!/bin/bash
# usage: build_mix.sh voice_raw.wav out_mix.wav   (Day N F9 audio: voice chain, her Day 5 music looped, SFX)
set -e
VR=$1; OUT=$2; LEAD=${3:-0}; H=/home/user/jasmine-ai-video-factory/video-factory/assets/sfx/hook; A=/home/user/jasmine-ai-video-factory/video-factory/assets
M=$A/music/2026-12-15_day-5-bgm_from-jasmine.mov; S=$A/sfx/day-n
D=$(python3 -c "print($(ffprobe -v error -show_entries format=duration -of csv=p=0 $VR)+$LEAD)")
ffmpeg -v error -y -i $VR -af "highpass=f=80,afftdn=nr=10:nf=-40,loudnorm=I=-14:TP=-1.5:LRA=11,volume=${VOICEGAIN:-0}dB,adelay=$(python3 -c "print(int($LEAD*1000))"):all=1" -ar 48000 -ac 2 /tmp/claude-0/s/674802076030/scratchpad/d6/voice.wav
L=$(python3 -c "print(int($LEAD*1000))"); SK=${SKIPMS:-0}  # SKIPMS: ms removed at 8.6 s (v9: "茉莉AI创业" cut)
FO=$(python3 -c "print($D-1.3)")
# music: MUSIC=<file> uses that track once (no loop), with MUSEXPR as its volume; otherwise the Day 5 track looped twice
if [ -n "$MUSIC" ]; then M=$MUSIC; MUSF="[1:a]aresample=48000,atrim=0:$D,volume='${MUSEXPR:-0.3}':eval=frame,afade=t=in:d=0.3,afade=t=out:st=$FO:d=1.3[mus];[2:a]anullsink;"; else MUSF="[1:a]aresample=48000[m1];[2:a]aresample=48000[m2];[m1][m2]acrossfade=d=1.0[mus0];[mus0]atrim=0:$D,volume=${MUSVOL:-0.55},afade=t=out:st=$FO:d=1.3[mus];"; fi
ffmpeg -v error -y -i /tmp/claude-0/s/674802076030/scratchpad/d6/voice.wav -i $M -i $M \
 -i $S/06_typing.wav -i $S/07_bo-keypoint.wav -i $S/10_mouse-click.wav -i $S/13_list-click-a.wav -i $S/08_ding-keypoint.wav -i $H/h01.wav -i $H/h02.wav -filter_complex "
$MUSF
[3:a]atrim=0:0.85,afade=t=out:st=0.6:d=0.25,volume=-3dB,adelay=$L|$L[ty];
[8:a]atrim=0:1.8,acompressor=threshold=-30dB:ratio=6:attack=1:release=250:makeup=1,volume=${DINGDB:-4}dB,afade=t=out:st=0.55:d=0.8,adelay=60|60[dn];[9:a]volume=0,atrim=0:0.1[hb];
[4:a]volume=0dB,adelay=$((4120+L))|$((4120+L))[bo];
[5:a]volume=-2dB,adelay=$((9220-SK+L))|$((9220-SK+L))[mc];
[6:a]asplit=8[l0][l1][l2][l3][l4][l5][l6][l7];
[l0]volume=-4dB,adelay=$((11250-SK+L))|$((11250-SK+L))[c0];[l1]volume=-4dB,adelay=$((11870-SK+L))|$((11870-SK+L))[c1];[l2]volume=-4dB,adelay=$((12490-SK+L))|$((12490-SK+L))[c2];[l3]volume=-4dB,adelay=$((13110-SK+L))|$((13110-SK+L))[c3];
[l4]adelay=$((26840-SK+L))|$((26840-SK+L))[j0];[l5]adelay=$((27860-SK+L))|$((27860-SK+L))[j1];[l6]adelay=$((29520-SK+L))|$((29520-SK+L))[j2];[l7]adelay=$((31550-SK+L))|$((31550-SK+L))[j3];
[7:a]volume=4dB,adelay=$((35450-SK+L))|$((35450-SK+L))[dg];
[0:a][dn][hb][mus][ty][bo][mc][c0][c1][c2][c3][j0][j1][j2][j3][dg]amix=inputs=16:normalize=0:duration=first,atrim=0:$D,volume=-0.6dB,alimiter=limit=0.8:level=false[o]" -map "[o]" -ar 48000 $OUT
ffmpeg -nostats -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
