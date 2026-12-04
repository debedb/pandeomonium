# #74 strip 1 (the dream): panels in parallel. Args select panels. refs/bedroom.png and refs/stage.png are the first renders of panels 1 and 2, kept as the room references.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/calendars/s1; cd ~/g/git.debedb/pandeomonium-renders/calendars/s1; R=../refs
refs(){ case $1 in
  1) echo $R/bedroom.png $R/shuf.png;;
  2) echo $R/shuf.png;;
  3) echo $R/stage.png $R/shuf.png $R/kapuro.png $R/kapuro2.png $R/kondina.png $R/kondina2.png;;
  4) echo $R/stage.png $R/shuf.png $R/kapuro.png $R/kapuro2.png $R/kondina.png $R/kondina2.png;;
  5) echo $R/stage.png $R/shuf.png $R/kapuro.png $R/kondina.png $R/kuryokhin.png $R/zappa.png;;
  6) echo $R/bedroom.png $R/shuf.png;;
esac; }
for i in ${@:-1 2}; do
  python3 - "$P" $i > pr-$i.txt <<'PY'
import sys
P, i = sys.argv[1], sys.argv[2]
cast = dict(l.split("=", 1) for l in open(f"{P}/cast.txt").read().splitlines() if l)
t = open(f"{P}/style.txt").read() + open(f"{P}/p{i}.txt").read()
for k, v in cast.items():
    t = t.replace(k, v, 1).replace(k, v.split(" (")[0])
print(t)
PY
  (for k in 1 2 3; do SIZE=1536x1024 python3 $G pr-$i.txt c$i.png $(refs $i) > g$i.log 2>&1 && break; sleep 20; done) &
done
wait
for i in ${@:-1 2}; do echo "c$i: $(head -c 300 g$i.log)"; done
