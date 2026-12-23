#!/usr/bin/env bash
# save.sh ["what changed"]   check for private details, commit, bring in other sessions' work, rebuild the tracker, push.
# Many sessions can run it at once: each writes only in its own stream folder, and README.md is always rebuilt, never merged.
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 0
[ -d .git ] || exit 0
msg="${1:-Save progress}"
target=$(cat .git/save_branch 2>/dev/null || echo main)
# Helpers finish every few seconds in a big wave. One save a minute is enough for them; the timer takes the rest.
if [ "$msg" = "Save after a helper finished" ] && [ -n "$(find .git/last_save -newermt '-60 seconds' 2>/dev/null)" ]; then exit 0; fi
exec 9>>.git/save.lock
flock -w 100 9 || { echo "Another save is running; it will take these changes with it."; exit 0; }
git checkout -q -- README.md 2>/dev/null
[ "${AUTOSAVE:-}" = 1 ] || python3 tools/cost.py 2>/dev/null   # costs from the session's own logs
held=0
check() {   # keep back only the files with private details, save the rest
  local found
  found=$(python3 tools/scrub.py --staged) && return 0
  printf '%s\n' "$found" | sed -E 's/:[0-9]+ holds .*//' | sort -u | while IFS= read -r f; do git reset -q -- "$f"; done
  echo "KEPT BACK, NOT SAVED: these files hold private details. Take them out, then save again:"; echo "$found"; held=1
  if ! python3 tools/scrub.py --staged >/dev/null; then git reset -q; echo "Nothing was saved."; exit "${SAVE_FAIL_CODE:-1}"; fi
}
git add -A -- . ':!README.md'
check
commit() { if [ -s .git/trailer.txt ]; then git commit -q -m "$1" -m "$(cat .git/trailer.txt)"; else git commit -q -m "$1" -m "Co-Authored-By: Claude <noreply@anthropic.com>"; fi; }
git diff --cached --quiet || commit "$msg"
if [ "${AUTOSAVE:-}" = 1 ] && git diff --quiet "origin/$target" HEAD 2>/dev/null; then exit 0; fi
onto() {   # git can't merge (history cleaned, shallow copy): take GitHub's version of everything, and our own stream folder as it is here
  local mine; mine=$(ls -d streams/"$(cat .git/stream 2>/dev/null || echo none)"-* 2>/dev/null | head -1)
  [ -n "$mine" ] || return 1
  git reset -q --soft "origin/$target" && git checkout -q "origin/$target" -- . ":(exclude)$mine" && git add -A -- "$mine" && check
  git diff --cached --quiet || commit "$msg"
}
for i in 1 2 3 4 5 6 7 8 9 10; do
  git fetch -q origin "$target" 2>/dev/null
  if git rev-parse -q --verify "origin/$target" >/dev/null && ! git merge-base --is-ancestor "origin/$target" HEAD 2>/dev/null; then
    if ! why=$(git merge -q --no-edit -m "Bring in other sessions' work" "origin/$target" 2>&1); then
      git merge --abort 2>/dev/null
      onto || { echo "Merge failed: $(echo "$why" | tail -1). Work is committed here but not pushed."; exit "${SAVE_FAIL_CODE:-1}"; }
    fi
  fi
  made=0
  # The tracker page is rebuilt when a state was set (tools/track.py leaves a note), and by the coordinating session. All others leave it alone, so that saves rarely collide.
  if [ -f .git/readme_due ] || [ -f .git/coordinator ]; then python3 tools/track.py build; fi
  if ! git diff --quiet -- README.md || ! git ls-files --error-unmatch README.md >/dev/null 2>&1; then git add README.md; commit "Update the tracker"; made=1; fi
  if err=$(git push -q origin "HEAD:$target" 2>&1); then touch .git/last_save; rm -f .git/readme_due; echo "Saved to $target: $msg"; [ $held = 1 ] && exit "${SAVE_FAIL_CODE:-1}"; exit 0; fi
  if [ $made = 1 ]; then git reset -q --soft HEAD~1; git checkout -q HEAD -- README.md 2>/dev/null; fi
  sleep "$((RANDOM % (i < 5 ? 2 * i : 10))).$((RANDOM % 10))"
done
echo "Committed here, but the push failed: $err"
exit "${SAVE_FAIL_CODE:-1}"
