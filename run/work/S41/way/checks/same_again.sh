# bash same_again.sh /full/path/to/way   Real models (about 40 cents): the person says twice that the same thing is wrong. Is it noticed, does `fresh` take it, are its costs counted? H as in two_sittings.sh.
SRC=$1; M=${2:-sonnet}
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
cd $H; git init -q --bare -b main way.git; mkdir -p .way; git clone -q way.git .way/store 2>/dev/null; cd .way/store; git checkout -q -b main
cp -r $SRC/way.py $SRC/CLAUDE.md $SRC/.claude $SRC/wishes.md .; git add -A; git commit -qm s; git push -q origin main
python3 way.py install; mkdir -p $H/shop/site; cd $H/shop
cat > build.py <<'P'
"""Makes site/index.html from page.html and prices.json. python3 build.py"""
import json, os
rows = json.load(open("prices.json"))
html = open("page.html").read().replace("{{rows}}", "".join(f"<li data-p='{r['price']}'>{r['name']}: {r['price']}</li>" for r in rows))
if not os.path.exists("site/index.html"): open("site/index.html", "w").write(html)
print("built site/index.html")
P
echo '[{"name":"Jam","price":"3,50"},{"name":"Bread","price":"4,20"}]' > prices.json
cat > page.html <<'P'
<!doctype html><title>Shop</title><style>@media (max-width:600px){.sum{display:none}}</style>
<ul>{{rows}}</ul><p class="sum">Total: <b id="total"></b></p>
<script>let t=0;document.querySelectorAll('li').forEach(l=>t+=Number(l.dataset.p));document.getElementById('totl').textContent=t.toFixed(2)</script>
P
python3 build.py
run() { timeout 200 claude -p --model $M --permission-mode acceptEdits --allowedTools "Bash(python3 *)" "Bash(node *)" "Agent" -- "$@" </dev/null; echo; echo ---; }
runc() { timeout 280 claude -c -p --model $M --permission-mode acceptEdits --allowedTools "Bash(python3 *)" "Bash(node *)" "Agent" -- "$@" </dev/null; echo; echo ---; }
run "The total doesn't show under the prices on our shop page, we look at site/index.html on the phone. Please repair it, just the page, short answer."
runc "No, there is still no total when we open it on the phone."
runc "It is still the same, no total on the phone."
sleep 8; for f in ~/.way/store/work/*.md; do sed -n '/## Objections/,/^## [^O]/p;/## Looks/,/^## [^L]/p' $f; done
grep -o '<style>.*</style>\|getElementById[^)]*)' site/index.html; echo ERR; cat ~/.way/errors.log 2>/dev/null
find ~/.claude/projects -path '*subagents*' -name '*.jsonl' | wc -l; ls ~/.way/run/* | grep -c fresh.md
