import sys,wave,numpy as np,json
def load(p):
    w=wave.open(p);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768;return x,w.getframerate()
out={}
for id in sys.argv[1:]:
    x,sr=load(f'a{id}.wav');h=int(.02*sr);n=len(x)//h
    db=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
    th=np.percentile(db,10)+8
    q=db<th;runs=[];i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]:j+=1
            if (j-i)*.02>=.15: runs.append((round(i*.02,2),round(j*.02,2)))
            i=j
        else:i+=1
    out[id]=runs;print(id,len(x)/sr,runs)
json.dump(out,open('pauses.json','w'))
