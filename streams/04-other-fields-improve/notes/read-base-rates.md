# Stream 04: careful reading of the base-rate sources (helper read-base-rates)

Claims: claims/read-base-rates.jsonl (04-read-base-rates-01 to 11; the 10 to 20% figure stays as 04-ideas-tested-21).

## Azevedo et al., "A/B testing with fat tails" (2019 working paper)
**Shipping rule.** Ship if and only if the posterior mean is positive (Proposition 1). This is the shrunk estimate, not the raw one, and not p<0.05. In the typical Bing experiment the implied threshold is t = 0.472, and it gains 28.16% more than the p<0.05 rule, as computed inside their own fitted model.

**It assumes shipping is free.** Payoff is the sum of true effects of shipped ideas, with no cost per feature. The authors say practitioners are stricter because features cost something and complicate the codebase; p<0.05 becomes optimal for a typical experiment if that cost equals a 0.0055% success-rate gain. So the paper does not show that p<0.05 is too strict once rules have running costs. A neutral change (posterior mean zero) is worth nothing with free shipping and is a loss with any cost.

**Small samples.** Lean testing is optimal for tail coefficient below 3 (Bing: 1.31). Conditions: payoff linear and unbounded (if payoff is only win or lose, the threshold becomes 2), fixed costs per test small, extra ideas as good as current ones, additive effects. With a negative prior mean, the t needed to ship grows without limit as samples shrink. "Lean" means many tests and keeping outliers, not accepting weak results.

## Kohavi and Thomke (HBR 2017)
"only about 10% to 20% of experiments ... generate positive results" (Google and Bing). Microsoft as a whole: "one-third prove effective, one-third have neutral results, and one-third have negative results". No counts, period or significance rule. It gives a base rate and no shipping rule that we relied on. The 2012 slides (old claim 01) state the thirds with "statistically significant".

## Milkman et al. 2021
45% is of 53 experimental conditions, unadjusted P<0.05, against a placebo control, during four weeks. All winners contained the baseline package (planning, reminders, micro-incentives). Against that baseline only five did better, and the authors call those estimates probably inflated. 8% is significantly more visits than placebo in the four weeks after, against 2.5% by chance. Forecasts: pooled r = 0.02; 9.1 times too optimistic.

## Corrections to earlier claims
- 14: "54 interventions" at 45% should read 53 conditions against placebo; the figure says little about adding one feature to a working baseline.
- 07: "lean" holds only under the cost and payoff assumptions above.
- 08: the paper's criticism of p<0.05 assumes free shipping, and says so.

## For the person's case (our reading)
None of the sources studies instruction cards or an AI worker. The structure carries over: keep an edit when shrunk expected gain exceeds its running cost. "Not worse" is unsupported: it keeps edits with no expected gain that still cost. "Only wins at p<0.05" is stricter than the model's optimum unless the running cost is large. The difficulty is that there is no fitted prior here. With very few cases, the data barely move a sensible prior, so the decision is mostly the prior plus the cost. A prior with a negative or zero mean is plausible given the base rates, but no source measures it for procedure edits.
