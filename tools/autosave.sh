#!/usr/bin/env bash
# autosave.sh   started by the session hook. Saves every two and a half minutes while this machine is up.
cd "$(dirname "${BASH_SOURCE[0]}")/.." || exit 0
[ -d .git ] || exit 0
pid=.git/autosave.pid
if [ -f $pid ] && grep -q autosave.pid "/proc/$(cat $pid)/cmdline" 2>/dev/null; then exit 0; fi
nohup bash -c 'echo $$ > .git/autosave.pid; while sleep 150; do AUTOSAVE=1 bash tools/save.sh "Autosave" >> .git/autosave.log 2>&1; done' >/dev/null 2>&1 &
exit 0
