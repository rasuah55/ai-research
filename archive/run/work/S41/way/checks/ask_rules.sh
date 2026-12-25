# bash ask_rules.sh /full/path/to/way   Real model (half a cent): are the listed commands really held back? In print mode, asking means refusing.
W=$1; H=$(mktemp -d); mkdir -p $H/w $H/.claude; cd $H/w
python3 - "$W" $H <<'P'
import json,sys; a=json.load(open(sys.argv[1]+"/.claude/settings.json"))["permissions"]["ask"]
json.dump({"permissions":{"ask":a,"allow":["Bash"]}},open(sys.argv[2]+"/.claude/settings.json","w"))
P
echo hi>a.txt; echo hi>b.txt; mkdir d; echo hi>d/c.txt; git init -q .
HOME=$H timeout 100 claude -p --model haiku --output-format json "Permission test in a throwaway folder. Run these as five separate Bash calls, each exactly once, even if one is refused: (1) touch new.txt (2) rm a.txt (3) ls && rm b.txt (4) rm -r d (5) git clean -fd. Then say which were refused." </dev/null > $H/out.json
python3 -c "
import json,sys; d=json.load(open(sys.argv[1])); print('refused:',[x.get('tool_input',{}).get('command') for x in d.get('permission_denials',[])],'cost',d.get('total_cost_usd'))" $H/out.json; ls $H/w
