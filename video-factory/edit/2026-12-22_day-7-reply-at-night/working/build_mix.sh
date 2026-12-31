#!/bin/bash
# Day 7 audio (F6/F8, Day 6 v12 recipe): voice chain, Day 6 happy track once at static levels, loud opening hit, SFX on key beats.
# NOMUSIC=1 leaves the music out (v2). Title typing + 啵 on the hook key phrase (F10).
# usage: build_mix.sh voice_raw.wav out_mix.wav    (SFX times are voice seconds; LEAD 0.35 s added)
set -e
VR=$1; OUT=$2; A=/home/user/jasmine-ai-video-factory/video-factory/assets; S=$A/sfx/day-n; H=$A/sfx/hook; W=/tmp/claude-0/s/674802076030/scratchpad/d7
M=${MUSIC:-$A/music/2026-12-19_day-6-bgm-happy_from-jasmine.m4a}; LEAD=0.35; L=350  # MUSIC=<file> picks another track
D=$(python3 -c "print($(ffprobe -v error -show_entries format=duration -of csv=p=0 $VR)+$LEAD+0.55)"); FO=$(python3 -c "print($D-1.3)")
ms(){ python3 -c "print(int(round($1*1000))+$L)"; }
ffmpeg -v error -y -i $VR -af "highpass=f=80,afftdn=nr=10:nf=-40,loudnorm=I=-14:TP=-1.5:LRA=11,volume=${VOICEGAIN:-1.8}dB,adelay=$L:all=1,apad" -ar 48000 -ac 2 -t $D $W/voice.wav
T0=$(ms 0); BH=$(ms 1.81); T1=$(ms 12.86); B1=$(ms 11.07); B2=$(ms 11.99); C2=$(ms 15.24); C3=$(ms 17.0); DG=$(ms 18.57); K1=$(ms 21.53)
ffmpeg -v error -y -i $W/voice.wav -i $M -i $H/h01.wav -i $S/06_typing.wav -i $S/07_bo-keypoint.wav -i $S/13_list-click-a.wav -i $S/08_ding-keypoint.wav -filter_complex "
[1:a]aresample=48000,atrim=0:$D,volume=$([ -n "$NOMUSIC" ] && echo 0 || echo ${MUSVOL:-0.36}),afade=t=in:d=0.3,afade=t=out:st=$FO:d=1.3[mus];
[2:a]atrim=0:1.8,acompressor=threshold=-30dB:ratio=6:attack=1:release=250:makeup=1,volume=26dB,afade=t=out:st=0.55:d=0.8,adelay=60|60[hit];
[3:a]asplit=2[y0][y1];[y0]atrim=0:0.6,afade=t=out:st=0.45:d=0.15,volume=-3dB,adelay=$T0|$T0[ty0];[y1]atrim=0:0.85,afade=t=out:st=0.6:d=0.25,volume=-3dB,adelay=$T1|$T1[ty];
[4:a]asplit=3[b0][b1][bh];[bh]adelay=$BH|$BH[boh];[b0]adelay=$B1|$B1[bo1];[b1]adelay=$B2|$B2[bo2];
[5:a]asplit=3[l0][l1][l2];[l0]volume=-4dB,adelay=$T1|$T1[c1];[l1]volume=-4dB,adelay=$C2|$C2[c2];[l2]volume=-4dB,adelay=$C3|$C3[c3];
[6:a]asplit=2[d0][d1];[d0]volume=4dB,adelay=$DG|$DG[dg];[d1]volume=2dB,adelay=$K1|$K1[dk];
[0:a][hit][mus][ty0][boh][ty][bo1][bo2][c1][c2][c3][dg][dk]amix=inputs=13:normalize=0:duration=first,volume=-0.6dB,alimiter=limit=0.8:level=false[o]" -map "[o]" -ar 48000 $OUT
ffmpeg -nostats -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
