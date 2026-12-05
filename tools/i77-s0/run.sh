# #77 strip 0 (hey zeus): args select panels. Run 4 first: it sets Zeus's likeness and both costumes; then 1 2 3 5 use c4.png as the panel reference.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/bridge/s0; cd ~/g/git.debedb/pandeomonium-renders/bridge/s0; R=../refs
J="$R/jesus.png $R/s400-c6.png"; M="$R/mcclane.png $R/mcclane2.png"
refs(){ case $1 in
  4) echo $J $M;;
  1) echo c4.png $J $M;;
  2) echo c4.png $J;;
  3) echo c4.png;;
  5) echo c4.png $J;;
esac; }
size(){ case $1 in 4|5) echo 1536x1024;; *) echo 1024x1024;; esac; }
for i in ${@:-4}; do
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
for i in ${@:-4}; do echo "c$i: $(head -c 300 g$i.log)"; done
