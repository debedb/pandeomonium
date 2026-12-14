# #83: swap the re-rendered strip into the published post 556 in place (keeps status and nav links), with its original alt text.
set -a; . ~/.bash_profile >/dev/null 2>&1; set +a
T=$(cd "$(dirname "$0")/.." && pwd)
python3 - "$T" <<'PY'
import re, subprocess, sys, os
T = sys.argv[1]
s = open(f"{T}/i74-s2/draft.py").read()
ns = {}; exec(re.search(r"^ALT = .*$", s, re.M).group(0), ns)
subprocess.run([sys.executable, f"{T}/pandeomonium/update212.py", "i74-s2",
                os.path.expanduser("~/g/git.debedb/pandeomonium-renders/calendars/s2/s74-2.png"), ns["ALT"]], check=True)
PY
