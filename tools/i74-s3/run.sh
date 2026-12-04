# #74 strip 3 (the dice): args select panels. Run 1 first: panel 1 is the likeness and costume reference for 2 and 3.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/calendars/s3; cd ~/g/git.debedb/pandeomonium-renders/calendars/s3; R=../refs
refs(){ case $1 in
  1) echo $R/einstein.png $R/god.png;;
  2) echo c1.png $R/einstein.png $R/god.png;;
  3) echo c1.png $R/c-screen.png $R/c-joshua.png $R/hawking.png $R/c-clapton.png $R/c-cohen.png $R/c-cham.png $R/c-ricks-table.png;;
esac; }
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
  (for k in 1 2 3; do SIZE=1536x1024 python3 $G pr-$i.txt c$i.png $(refs $i) > g$i.log 2>&1 && break; sleep 20; done) &
done
wait
for i in ${@:-1}; do echo "c$i: $(head -c 300 g$i.log)"; done
