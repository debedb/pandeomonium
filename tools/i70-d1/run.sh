# #70 Proof of Delivery strip 1: panels in parallel. Args select panels.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/delivery/d1; cd ~/g/git.debedb/pandeomonium-renders/delivery/d1; R=../refs
refs(){ case $1 in
  1) echo $R/toms.png;;
  2) echo $R/george.png $R/c-kramer.png $R/author.png $R/orange-leather.png $R/holdaway.png;;
  3) echo $R/sloan.png;;
  4) echo $R/javits.png;;
  5) echo $R/bathroom.png $R/orange-leather.png $R/c-cliff.png $R/c-newman.png $R/pechkin-sharik.png $R/malone.png;;
esac; }
size(){ case $1 in 1) echo 1024x1536;; *) echo 1536x1024;; esac; }
for i in ${@:-1 2 3 4 5}; do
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
for i in ${@:-1 2 3 4 5}; do echo "c$i: $(head -c 300 g$i.log)"; done
