# Builds the cut list for the Day 6 challenge Reel from the chosen takes.
# Pauses (from pauses.py, 20 ms RMS, p10+8 dB, >=0.15 s) are cut to about 0.10 s (F9).
import json,sys
P=json.load(open(sys.argv[1]))  # pauses.json
OUT=sys.argv[2]
# take id, in, out (seconds in the take), extra cuts [(a,b)] removed entirely
TAKES=[('9421',0.00,11.30,[]),
       ('9424',1.80,8.20,[]),   # v2: starts at "我最近" (Jasmine cut "茉莉AI创业的第五天" on 2026-12-19)
       ('9425',0.00,6.92,[]),
       ('9431',0.00,4.98,[]),
       ('9430',7.20,26.96,[]),
       ('9432',0.44,2.40,[])]
M=0.05
pieces=[]
for id,a,b,extra in TAKES:
    cuts=[(s+M,e-M) for s,e in P[id] if s>a and e<b and e-s>=0.15]
    cuts+= [(x,y) for x,y in extra]
    cuts.sort(); cur=a; segs=[]
    for s,e in cuts:
        if s<cur: cur=max(cur,e); continue
        segs.append((cur,s)); cur=e
    segs.append((cur,b))
    pieces+=[{'take':id,'a':round(x,3),'b':round(y,3)} for x,y in segs if y-x>0.03]
t=0
for p in pieces: p['o']=round(t,3); t+=p['b']-p['a']
json.dump({'tempo':1.2,'pieces':pieces,'total_src':round(t,3)},open(OUT,'w'),indent=1)
print(len(pieces),'pieces', round(t,2),'s ->',round(t/1.2,2),'s at 1.2x')
