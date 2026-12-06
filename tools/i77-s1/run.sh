# #77 strip 1 (Wrong Bridge): args select panels. Run 1 2 3 4 first; 5 uses this strip's c3.png and c4.png as the Picard and McClane panel references.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/bridge/s1; cd ~/g/git.debedb/pandeomonium-renders/bridge/s1; R=../refs; S0=../s0
M="$R/mcclane.png $R/mcclane2.png $R/c-mcclane.png"
refs(){ case $1 in
  1) echo $R/bridge.png $R/picard.png $R/data.png $R/riker.png;;
  2) echo $R/bridge.png $R/picard.png;;
  3) echo $S0/c4.png $S0/c2.png $R/picard.png;;
  4) echo $S0/c4.png $M;;
  5) echo $S0/c4.png $S0/c5.png c4.png c3.png $R/mcclane.png $R/c-mcclane.png;;
esac; }
size(){ case $1 in 2|4) echo 1024x1024;; *) echo 1536x1024;; esac; }
for i in ${@:-1 2 3 4}; do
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
for i in ${@:-1 2 3 4}; do echo "c$i: $(head -c 300 g$i.log)"; done
