# #87 (How can the network intersect?): args select panels. Row 1 is c1, row 2 is 2a 2b 2c (the three grids), row 3 is 3a 3b 3c (their makers; 3a reworks c3), row 4 is c4.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/network; cd ~/g/git.debedb/pandeomonium-renders/network; R=refs
refs(){ case $1 in
  1) echo $R/c-slope.png $R/group.png $R/owl.png;;
  2) echo $R/c-slope.png;;
  3) echo $R/c-shortz.png $R/shortz-photo.png $R/c-slope.png;;
  4) echo c3.png $R/c-gilliam.png $R/shortz-photo.png;;
  2a) echo c3.png;;
  2b) echo $R/green-tetris.png;;
  2c) echo $R/c-crubellier.png;;
  3a) echo c3.png $R/owl.png $R/shortz-photo.png;;
  3b) echo $R/green-tetris.png $R/cat.png;;
  3c) echo $R/c-perec.png;;
  4o) echo c4.png c3a.png $R/owl.png;;   # c4 with the owl on Shortz's shoulder, as in 3a
esac; }
size(){ case $1 in 2?|3?) echo 1024x1536;; *) echo 1536x1024;; esac; }
for i in ${@:-1 2 3}; do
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
for i in ${@:-1 2 3}; do echo "c$i: $(head -c 300 g$i.log)"; done
