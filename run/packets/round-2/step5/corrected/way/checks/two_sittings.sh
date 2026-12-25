# bash two_sittings.sh /full/path/to/way   Real models (about 30 cents): two jobs side by side, headings in the words, a lasting wish, then a second sitting. Low limits. Set H to an empty folder; HOME must be that folder too.
SRC=$1
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
cd $H; git init -q --bare -b main way.git; mkdir -p .way; git clone -q way.git .way/store 2>/dev/null; cd .way/store; git checkout -q -b main
cp -r $SRC/way.py $SRC/CLAUDE.md $SRC/.claude $SRC/wishes.md .; echo '{"answer":0.004,"every":0.2}' > settings.json; git add -A; git commit -qm s; git push -q origin main
python3 way.py install; mkdir -p $H/choir $H/gate; cd $H/choir
printf 'item,amount,paid_by\nhall,400,choir\nmusic sheets,120,choir\ntravel,300,club\nposters,80,club\n' > costs.csv
run() { timeout 110 claude -p --model sonnet --permission-mode acceptEdits "$@" </dev/null; echo; echo ---; }
(cd $H/gate; run "Write gate.txt with one line of text for a sign at our garden gate. Never mention the dog." > $H/g.txt; run -c "Shorter please." >> $H/g.txt) &
P1='Read costs.csv and write plan.md: how to save 100 on our evening, in at most five lines.
## Limits
The choir must never pay more, whatever happens.
## Style
No tables.'
run "$P1"; run -c "Good. From now on always give me amounts with the currency, euros. And is the hall the biggest item?"
wait; sleep 12; echo "WISHES:"; cat ~/.way/store/wishes.md; ls ~/.way/store/work ~/.way/store/unread
run "Go on with the plan for the choir evening from before: find another 50 to save, and put it in plan.md."
sleep 5; cat plan.md; echo; echo ERR; cat ~/.way/errors.log 2>/dev/null; git -C $H/way.git ls-tree -r --name-only main
