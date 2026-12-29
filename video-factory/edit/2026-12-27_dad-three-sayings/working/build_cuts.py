# Pause cuts, time map, captions and pictures for the dad three-sayings Reel (template: home-with-dad v10, Part G).
import json,sys
TEMPO=1.1; OUT=sys.argv[1] if len(sys.argv)>1 else 'cuts_v1.json'
START=0.58; SRC_END=48.8
RUNS=[(8.46,8.66),(10.36,10.56),(17.92,18.16),(18.42,18.6),(22.22,22.38),(24.02,24.34),(25.5,25.82),(27.12,27.38),(28.84,29.6),(30.26,30.44),(31.9,32.14),(33.34,33.5),(34.92,35.4),(41.6,41.88),(43.8,44.02)]
KEEP_PAUSE={(28.84,29.6):0.40,(34.92,35.4):0.35,(43.8,44.02):0.22}  # breath before 第三 and before the turn
EDGE=0.11
keep=[];cur=START
for a,b in RUNS:
    lead=KEEP_PAUSE.get((a,b),2*EDGE)/2
    ca,cb=a+lead,b-lead
    if cb-ca>0.04: keep.append([round(cur,3),round(ca,3)]); cur=cb
keep.append([round(cur,3),SRC_END])
CAPS=[(0.58,'我爸爸很常跟我讲的三句话'),(2.58,'很扎心又真实'),(3.92,'尤其是第三句'),(5.28,'如果今天也是二十几岁的话'),(7.02,'记得把这个影片看完'),
(8.58,'第一'),(8.88,'做什么事情都要规划'),(10.50,'不管是在事业、生活'),(12.14,'连找另一半都是'),(13.60,'他说你今天的结果'),(14.84,'都是规划出来的'),(16.48,'而不是顺其自然'),
(18.08,'第二'),(18.64,'年轻的时候赚到钱'),(19.96,'就要懂得存起来'),(21.18,'不要乱花'),(22.36,'因为他看过太多人'),(24.32,'年轻的时候乱花'),(25.80,'老了没有体力再拼'),(27.38,'日子反而过得更辛苦'),
(29.50,'第三'),(30.42,'结果不会陪你演戏'),(32.04,'你每天都在做什么'),(33.60,'时间会告诉你答案'),
(35.36,'以前还没出社会'),(36.68,'听了真的没什么感觉'),(38.34,'可是越长大'),(39.20,'越体会到'),(40.14,'原来长辈的几句话'),(41.84,'可以让你少走二十年的弯路'),
(44.18,'那你呢'),(44.94,'你爸爸最常跟你讲的'),(46.00,'一句话是什么'),(47.34,'留言告诉我')]
# (source-voice time, kind, clip id, clip offset s, clip speed)
VIS=[(0.0,'v','8999',0.0,0.75),(8.5,'v','3990',0.0,1),(12.1,'v','8710',0.0,1),(13.55,'v','8184',0.0,1),
(18.0,'v','7714',0.0,1),(22.3,'v','4152',0.0,1),(25.7,'v','4252',0.0,1),
(29.4,'v','work0',0.0,1),(32.0,'v','8995',2.0,1),
(35.3,'v','6892',0.0,1),(38.3,'v','1681',0.0,1),(41.7,'v','8754',4.3,1),(44.1,'v','8999',0.0,0.75)]
NUMS=[(8.5,'1'),(18.0,'2'),(29.4,'3'),(35.3,'')]   # big number for each saying
json.dump({'keep':keep,'tempo':TEMPO,'caps':CAPS,'vis':VIS,'nums':NUMS,'src_end':SRC_END,'lead':0.6,'flash_src':[35.3],'title_until_src':8.5},open(OUT,'w'),ensure_ascii=False,indent=1)
def O(t):
    acc=0
    for a,b in keep:
        if t<a: return acc/TEMPO
        if t<=b: return (acc+t-a)/TEMPO
        acc+=b-a
    return acc/TEMPO
print('out voice',round(O(SRC_END),2))
for v in VIS: print(v[2], round(O(v[0]),2))
