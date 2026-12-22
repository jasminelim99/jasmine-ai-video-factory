# Cut list for Day 7 (F9): every pause >= 0.15 s is cut to about 0.10 s; the voice then runs at 1.2x.
import json,sys
P=json.load(open(sys.argv[1])); A,B=0.10,31.56; M=0.05
segs=[];cur=A
for s,e in P:
    if e<=A or s>=B: continue
    segs.append((cur,s+M)); cur=e-M
segs.append((cur,B))
pieces=[];t=0
for a,b in segs:
    if b-a>0.03: pieces.append({'a':round(a,3),'b':round(b,3),'o':round(t,3)}); t+=b-a
json.dump({'tempo':1.2,'pieces':pieces,'total_src':round(t,3)},open(sys.argv[2],'w'),indent=1)
print(len(pieces),round(t,2),round(t/1.2,2))
