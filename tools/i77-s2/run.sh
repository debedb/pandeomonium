# #77 strip 2 (the observation lounge): args select panels. Run 2 3 4 5 7 first, then sheet.py and 1 (panel 1 takes its nine likenesses from that sheet), then 6, which uses panels 1 and 7.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/bridge/s2; cd ~/g/git.debedb/pandeomonium-renders/bridge/s2; R=../refs; S1=../s1
L="$R/lounge.png $R/lounge2.png"
refs(){ case $1 in
  1) echo $R/lounge-s.png $R/cast-s2.png;;   # cast-s2.png: one sheet tiled from the Wrong Bridge wide shot and this strip's close-ups; one sheet keeps the request small
  2) echo $R/lounge2.png $S1/c4.png;;
  3) echo $R/lounge2.png $R/gowron.png $R/gowron2.png;;
  4) echo $R/lecter.png $R/hopkins.png;;
  5) echo $R/lounge2.png $R/kosh.png $R/shadow.png;;
  6) echo c7.png c1.png;;   # the beat before the ruling: Judy from panel 7, the others from the wide shot
  7) echo c6-v1.png $R/judy.png $R/judy2.png;;   # c6-v1.png: the first, silent eye-roll render, kept as the likeness
esac; }
size(){ case $1 in 1|6|7) echo 1536x1024;; *) echo 1024x1024;; esac; }
for i in ${@:-2 3 4 5 7}; do
  python3 - "$P" $i > pr-$i.txt <<'PY'
import sys
P, i = sys.argv[1], sys.argv[2]
cast = dict(l.split("=", 1) for l in open(f"{P}/cast.txt").read().splitlines() if l)
t = open(f"{P}/style.txt").read() + open(f"{P}/p{i}.txt").read()
for k, v in cast.items():
    t = t.replace(k, v, 1).replace(k, v.split(" (")[0])
print(t)
PY
  (for k in 1 2 3; do SIZE=$(size $i) python3 $G pr-$i.txt c$i.png $(refs $i) > g$i.log 2>&1 && break; sleep 20; done) &
done
wait
for i in ${@:-2 3 4 5 7}; do echo "c$i: $(head -c 300 g$i.log)"; done
