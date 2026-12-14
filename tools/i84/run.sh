# #84 (И мой сурок со мною): args select panels. Run 1 and 4 first; 2 and 3 take the cave, bed and costumes from c1.png.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/surok; cd ~/g/git.debedb/pandeomonium-renders/surok; R=refs
refs(){ case $1 in
  1) echo $R/c-tomb2.png $R/c-phil.png $R/c-nightstand.png $R/c-groundhog.png $R/rita-face.png $R/bed-film.png $R/plato.png;;
  2) echo c1.png $R/c-phil.png $R/rita-face.png $R/c-groundhog.png;;
  3) echo c3-v1.png c1.png $R/c-groundhog.png $R/coats.png;;   # c3-v1.png: the first render, kept for its layout
  4) echo $R/dmb-pair.png $R/dmb-faces.png;;
esac; }
for i in ${@:-1 4}; do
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
for i in ${@:-1 4}; do echo "c$i: $(head -c 300 g$i.log)"; done
