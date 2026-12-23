# Stream 02, helper few-cases: improving prompts or skills with 5 to 50 test cases

## What exists
Sixteen to nineteen saved claims (02-few-cases-01 to 19; 19 verified). Most come from three families: the winner's-curse paper (2612.35155), the replicate-noise paper (2612.15967), and the selection-noise study of GEPA and SkillOpt (2610.26020). Smaller items come from PACE (2606.08106), BranchCert (2611.41181), PESCO-RSI (2612.11856), a fragility study (2608.18066), and two paired-test papers (2605.30315, 2611.21651). Almost none of the sources test 7 to 30 cases directly. The usable evidence sits at n=40 to 120 and at 480-run noise studies.

## What works, what doesn't, and when
- Holding out a separate confirmation set helps. Cross-fitting at K=8 gave +4.83 pp (Consensus) and +4.43 pp (Argmax) over 48 paired runs versus a single-split holdout (claim 01), and cut confirmation MSE by 28-51% (claim 05).
- Greedy acceptance on a shared validation batch is biased. Per-step confirmation bias was +3.90 to +4.37 pp, against -0.54 to +0.23 pp for the cross-fitted rule (claim 04).
- Selection noise scales with sigma/sqrt(n) times sqrt(2 ln k). At n=100 and k=20 the noise scale was about 7.9 F1 points, and an accepted edit with +0.8 selection F1 lost 6.2 points on test (claim 10).
- Validation gains usually failed to transfer at small n. GEPA on HotpotQA (+1.3 val) gave -0.8 on test; SkillOpt on MATH-500 (n=50) gave +6.0 val and +0.4 test (claim 11). A counter-example with n=100, k=3 transferred (+4.36, p=0.0019) (claim 12).
- Keep-if-better on one run has no error control. A neutral candidate was accepted 45.8% of the time with best-of-one, 11.4% with peeking, against a nominal 5% (claim 06).
- Paired tests on 60 tasks have low power. Power was 7.9% for a 5-point gain and 56.3% for 10 points (claim 16). A paired exact test needs at least 6 one-directional discordant pairs (claim 16).

## What surprised me
Greedy acceptance on small reused dev sets committed 30-42% false modifications in the PACE testbed, yet the PACE gate avoided them with 0 of 5 audit-labelled false commits (claim 17). Fresh audit data (n=120) was used to check the gate (claim 19). The variance across runs rose in 71% of cases in the fragility study (claim 08).

## Our reading
Extrapolating the sigma/sqrt(n) formula to n=15 with sigma 0.323 and k=20 gives about 20 points of selection noise. Under that reading a gain of a few points on 7 to 30 cases is not evidence. For the user's range, an edit can only pass a paired test if it flips several cases in one direction. The sources do not show a method that validates a gain on new cases at n=10 to 30.

## Still open
- No source I opened tests the 7 to 30 case range directly. The "24-example dev set" source (120 held-out, 66.7% vs 8.34-point gap) was seen only in a web snippet and not located.
- Whether a fixing rule with a fresh held-out pool of 15 or so cases can show a real gain is untested.

## Sources not opened
- 2611.40028 (skill admission gate; meta only). https://arxiv.org/abs/2611.40028
- 2505.10736 (evaluation-subset selection for prompt optimization; partly read). https://arxiv.org/abs/2505.10736
- 2412.04291 (unchecked). https://arxiv.org/abs/2412.04291
