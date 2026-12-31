#!/bin/bash
# Demo mix (no voice yet): her Day 6 happy bgm, Day N opening hit h01, 13 list click per question, 08 ding on the end card.
A=../../../assets; END=24.0
ffmpeg -v error -y -i $A/music/2026-12-19_day-6-bgm-happy_from-jasmine.m4a -i $A/sfx/hook/h01.wav -i $A/sfx/day-n/13_list-click-a.wav -i $A/sfx/day-n/08_ding-keypoint.wav -filter_complex "\
[0:a]atrim=0:$END,asetpts=PTS-STARTPTS,loudnorm=I=-17:TP=-2,afade=t=in:d=0.3,afade=t=out:st=22.7:d=1.3,aresample=48000[m];\
[1:a]atrim=0:1.8,acompressor=threshold=-30dB:ratio=6:attack=1:release=250:makeup=1,volume=26dB,afade=t=out:st=0.55:d=0.8,aresample=48000,adelay=60:all=1[h];\
[2:a]aresample=48000,asplit=5[c0][c1][c2][c3][c4];[c0]adelay=3000:all=1[d0];[c1]adelay=3960:all=1[d1];[c2]adelay=4920:all=1[d2];[c3]adelay=5880:all=1[d3];[c4]adelay=6840:all=1[d4];\
[3:a]aresample=48000,adelay=20800:all=1[g];\
[m][h][d0][d1][d2][d3][d4][g]amix=inputs=8:normalize=0:duration=first,atrim=0:$END,alimiter=limit=0.9:level=disabled[o]" -map "[o]" -ac 2 -ar 48000 audio/mix_demo_v1.wav
