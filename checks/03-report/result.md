# Blind second reading, round 03-report

| Written by | Checked | Right | Overstated | Wrong or not there |
|---|---|---|---|---|
| report | 55 | 93% (83 to 97) | 7% (3 to 17) | 0% (0 to 7) |

Planted mistakes: 6 of 6 caught. In brackets: the range the true rate probably lies in (95%).

## Corrections

- `03 line 108` (report, overstated): the condition on the set of problems is there, but the paper says nothing about real work. Its nearest result covers only measurable functions on a continuous range, and its main point is that No Free Lunch does hold on continuous domains Better: The theorem needs a set of problems closed under permutation; no set of non-trivial measurable functions on a continuous range has that property. That real work does not form such a set needs another source.
- `03 line 125` (report, overstated): the formula, the 15 results and the largest gap of 3.0 (Llama-3.1-8B: 8.0 predicted, 11.0 reported) check out, but the fit is a little worse than stated. Redoing all 15 from the paper's tables gives an average gap of 0.84 points; 0.7 comes out only when overshoots and undershoots cancel (12 of the 15 are not above the reported figure). The paper itself gives no such average Better: ... predicted 15 results it reports after three or ten failures. The average gap was 0.8 points in size (0.7 too low on balance) and the largest 3.0, with nothing tuned.
- `03 line 7` (report, overstated): it holds only while the solver's error times the problem's difficulty is well below 1, and 'whatever the solver's precision' drops that condition. The final accuracy is also set by the working precision together with the residual precision, not by the check alone Better: In numerical computing, a rough solver plus a precise check ends up at an accuracy that does not depend on the solver's precision, as long as the problem is not too hard for the rough solver.
- `03 line 87` (report, overstated): the ordering rule and its conditions are right, but the last cell is not in the source: the paper simulates independent checks only, gives no 1% figure and leaves overlapping checks to future work Better: Cost ÷ chance of failing is the best order when costs add up and checks are independent. How close it stays with overlapping checks is not shown in this source; mark the 1% figure as the report's own simulation.
