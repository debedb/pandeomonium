# #77 strip 3 (It works on my machine): args select panels. Run 1 first, then 2 (God and the author from panel 1), then 3, 4 and 5 in order: each takes the desk, costumes and screen from the one before.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/bridge/s3; cd ~/g/git.debedb/pandeomonium-renders/bridge/s3; R=refs
refs(){ case $1 in
  1) echo $R/god.png $R/author.png;;
  2) echo c1.png $R/god.png $R/author.png;;
  3) echo c2.png $R/author.png;;
  4) echo c3.png $R/wall.png;;
  5) echo c4.png c3.png $R/author.png $R/ockham.png $R/ockham2.png;;   # c4.png: the screen, the duck and the deerstalker
esac; }
size(){ case $1 in 4|5) echo 1536x1024;; *) echo 1024x1024;; esac; }
for i in ${@:-1}; do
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
for i in ${@:-1}; do echo "c$i: $(head -c 300 g$i.log)"; done
