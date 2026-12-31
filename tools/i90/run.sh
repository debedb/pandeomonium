# #90 (Base Pairs & Brass Lamps): args select panels. Draw 1 first: it is the lab reference for the others.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
G=$(cd ~/g/git.debedb/pandeomonium/tools/pandeomonium && pwd)/gen212.py; P=$(cd "$(dirname "$0")" && pwd)
mkdir -p ~/g/git.debedb/pandeomonium-renders/basepairs; cd ~/g/git.debedb/pandeomonium-renders/basepairs; R=refs
D=$R/c-data.png; L=$R/c-lore.png; GE=$R/c-geordi.png; H=$R/holmes.png; PL="$R/c-plato.png $R/c-plato-hog.png"; A="$R/abby-lab.png $R/abby-face.png"
# refs are listed in the order the names below give them
refs(){ case $1 in
  1) echo $D $L $GE $H $PL $R/abby-lab.png;;
  1b) echo lab.png $H $R/c-hog.png;;
  1c) echo c1b.png lab.png;;
  3b) echo c3.png c1b.png;;
  8b) echo c8.png c6.png c1c.png;;
  8c) echo c8b.png c8.png $R/dinozzo.png;;
  2b|3c) echo c1c.png $D $L $GE;;
  5b) echo c1c.png $D $L $GE $H;;
  5c) echo c5b.png;;
  2|3) echo lab.png $D $L $GE;;
  4) echo lab.png $D $H;;
  5) echo lab.png $D $L $GE $H;;
  6) echo lab.png $D $A $R/gibbs.png;;
  7) echo lab.png $R/gibbs.png $A $R/dinozzo.png;;
  8) echo c1b.png $D $L $GE $H $R/gibbs.png $R/abby-lab.png $R/dinozzo.png $PL;;
esac; }
names(){ case $1 in
  1) echo "Data; Lore; Geordi; Elizabeth Holmes; Plato; Plato and the groundhog; the look of the lab (do not draw the woman in it)";;
  1b) echo "the lab; Elizabeth Holmes; the groundhog";;
  1c) echo "the picture to keep; the labels and clipboard";;
  3b) echo "the picture to keep; the gloved hand and brass drive";;
  8b) echo "the picture to keep; the woman with the cup; the brass drive and gloved hand";;
  8c) echo "the picture to keep; the man in the blue suit; his face";;
  2b|3c) echo "the lab; Data; Lore; Geordi";;
  5b) echo "the lab; Data; Lore; Geordi; Elizabeth Holmes";;
  5c) echo "the picture to keep";;
  2|3) echo "the lab; Data; Lore; Geordi";;
  4) echo "the lab; Data; Elizabeth Holmes";;
  5) echo "the lab; Data; Lore; Geordi; Elizabeth Holmes";;
  6) echo "the lab; Data; Abby; Abby; Gibbs";;
  7) echo "the lab; Gibbs; Abby; Abby; DiNozzo";;
  8) echo "the lab; Data; Lore; Geordi; Elizabeth Holmes; Gibbs; Abby; DiNozzo; Plato; Plato and the groundhog";;
esac; }
size(){ case $1 in 1|1b|1c|8|8b|8c) echo 1536x1024;; *) echo 1024x1024;; esac; }
for i in ${@:-1}; do
  python3 - "$P" $i "$(names $i)" > pr-$i.txt <<'PY'
import sys
P, i, names = sys.argv[1:4]
cast = dict(l.split("=", 1) for l in open(f"{P}/cast.txt").read().splitlines() if l)
t = open(f"{P}/style.txt").read() + open(f"{P}/p{i}.txt").read()
for k, v in cast.items():
    t = t.replace(k, v, 1).replace(k, v.split(" (")[0])
print("Reference images, in order: " + names + ".\n" + t)
PY
  (for k in 1 2 3; do SIZE=$(size $i) python3 $G pr-$i.txt c$i.png $(refs $i) > g$i.log 2>&1 && break; sleep 20; done) &
done
wait
for i in ${@:-1}; do echo "c$i: $(head -c 300 g$i.log)"; done
