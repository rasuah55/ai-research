"""Try low effort first, redo what fails at high effort: how good must the check be?

Inputs: Anthropic's own coding test with Opus 5.5 (platform.claude.com, "Optimizing for cost and intelligence"):
low 87.4% for $0.11, high 95.3% for $0.29, low then high with a perfect check about 97% for about $0.17.
Everything else follows by arithmetic. The cost of running the check itself is left out.
"""
LOW, HIGH, BOTH, C_LOW, C_HIGH, C_BOTH = .874, .953, .97, .11, .29, .17
fail = 1 - LOW
rescue = (BOTH - LOW) / fail                      # a failed task, redone at high effort, now right
c_redo_bad = (C_BOTH - C_LOW) / fail              # what redoing a failed task costs
right_again = (HIGH - fail * rescue) / LOW        # a task low got right, redone at high, still right
c_redo_good = (C_HIGH - fail * c_redo_bad) / LOW  # what redoing an already right task costs
print(f"redoing a failed task: right {100*rescue:.0f}% of the time, ${c_redo_bad:.2f}; redoing a right one: still right {100*right_again:.0f}%, ${c_redo_good:.2f}")
def policy(catches, false_alarm):
    acc = LOW * (1 - false_alarm) + LOW * false_alarm * right_again + fail * catches * rescue
    cost = C_LOW + fail * catches * c_redo_bad + LOW * false_alarm * c_redo_good
    return acc, cost
print(f"\n{'check':52s} solved   cost   against high effort throughout ({100*HIGH:.1f}%, ${C_HIGH})")
for name, c, f in [("perfect (the task's own tests)", 1, 0), ("misses 1 failure in 10", .9, 0), ("misses 1 in 5", .8, 0), ("misses 1 in 3", .667, 0), ("misses half", .5, 0),
                   ("an AI judge: catches 85%, wrongly rejects 30%", .85, .3), ("an AI judge: catches 60%, wrongly rejects 10%", .6, .1), ("no check, low effort only", 0, 0)]:
    a, c2 = policy(c, f); print(f"{name:52s} {100*a:5.1f}%  ${c2:.3f}  {100*(a-HIGH):+5.1f} points, {100*(c2/C_HIGH-1):+4.0f}% cost")
need = (HIGH - LOW) / (fail * rescue)
print(f"\nTo match high effort throughout, the check must catch at least {100*need:.0f}% of the failures (miss at most {100*(1-need):.0f}%).")

print("\nThe same saving in different ways, coding only (points and cost against the stronger setting on the same tasks)")
for name, pts, cost in [("Opus 5.5 low instead of high (vendor)", 87.4 - 95.3, .11 / .29), ("Opus 5.5 medium instead of high (vendor)", 92.8 - 95.3, .21 / .29),
                        ("Opus 5.5 low, failures redone at high (vendor)", 97 - 95.3, .17 / .29), ("Opus 5.5 low instead of medium, 134 tasks (vendor)", 63.0 - 72.1, 1.84 / 4.78),
                        ("Opus 5.5 + Haiku 5.5 workers, 134 tasks (vendor)", 67.9 - 72.1, 3.27 / 4.78), ("Opus 5.5 + small workers, 50 tasks (Waterloo, workers not priced)", 100 * (38 - 34) / 50, .69),
                        ("GPT-6.1-Sol + Qwen workers, 175 tasks (Waterloo)", 100 * ((46 + 63 + 29) - (46 + 63 + 29)) / 175, (50 * .139 + 75 * .266 + 50 * .806) / (50 * .244 + 75 * .617 + 50 * 2.110))]:
    print(f"   {name:68s} {pts:+5.1f} points for {100*cost:3.0f}% of the cost")
