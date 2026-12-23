# Stream 04: how often do tested improvement ideas help? (helper ideas-tested)

Claims are in streams/04-other-fields-improve/claims/ideas-tested.jsonl (IDs 04-ideas-tested-01 to 24, all verified against an opened source).

## What exists
- **Online experiments (Microsoft, Google, Bing).** Kohavi slides (2012) give the thirds split: 1/3 positive and significant, 1/3 flat, 1/3 negative and significant (claim 01). Kohavi and Thomke (HBR 2017) say only 10% to 20% of experiments at Google and Bing win (claim 21). Kohavi's slides also give 60-90% of ideas failing to move their target metric (claim 02). The underlying KDD papers were blocked (403), so these are secondary.
- **Fat tails.** Azevedo et al. (JPE 2020; working paper copy opened) fit a tail coefficient of 1.31 for Bing's success-rate metric, well below the thin-tail threshold of 3 (claim 06). Their model says that under fat tails, testing many small ideas beats a few big tests (claim 07). They also note that the usual rule of shipping any significant positive result is not optimal (claim 08).
- **Education RCTs.** Lortie-Forgues and Inglis (2019): 141 large RCTs, mean effect 0.06 SD, median Bayes factor 0.56 (claim 09). 80,000 Hours quotes an Arnold Foundation 2015 survey: about 90% of IES-commissioned education interventions and about 75% of DoL employment interventions had weak or no positive effects (claim 19). The 75% "most social programmes" figure is a 2008 rough estimate by the Coalition's David Anderson (claim 20).
- **Nudges.** DellaVigna and Linos: 8.7 pp in journal papers against 1.4 pp in Nudge Unit trials; publication-bias correction gives 3.16 pp (claims 12, 13). The working paper was used; the published version gives 8.0%, not 8.1%.
- **Drugs.** Wong, Siah and Lo (2019) give overall Phase 1 to approval of 13.8%, oncology 3.4% (claims 16 to 18). Their phase 2-to-3 figure (58.3%) is higher than Hay et al. 2014 (32.4%) as they report it. Hay 2014 itself was blocked; these numbers are second-hand.
- **Megastudy (Milkman 2021).** 45% of 54 designed gym interventions raised visits during the programme, but only 8% still did after four weeks (claim 14). Forecasts by professors, practitioners and online respondents had a pooled correlation of r = 0.02 with the observed effects (claim 15).
- **Experts predicting A/B winners.** A 2026 preprint reports 200+ conversion specialists averaging 29% on 8 real tests, at chance, and 15 experts scoring at chance (claim 23). GoodUI reports 59% accuracy on about 70,000 lay guesses (claim 24), an industry blog.

## What works, what does not
Across fields, the share of tested ideas with a clear positive effect is roughly 10% to 33% in online tests (10% to 20% in the Google/Bing statements; one-third in Microsoft's thirds split). In social-programme RCTs the 'weak or no positive effect' share is about 75% to 90% (claims 19, 20). Drug programmes reach approval about 14% of the time overall (claim 16), a different unit, so not directly comparable. Our reading: a sensible new rule has roughly a one-in-three to one-in-ten chance of a measurable gain, and expert forecasts add little.

## What surprised us
- Expert forecasts were near chance in both the megastudy and the A/B prediction preprint (claims 15, 23).
- Journal effects shrink by more than half after publication-bias correction (claim 13).

## Open
- Winner's curse: Meta (2025) says difference-in-means estimates are upwardly biased after selection (claim 11), but I found no field-wide rate for how much a shipped winner shrinks. Not settled.
- Hay 2014 full text (paywalled), Kohavi et al. KDD 2013 and Trustworthy Online Controlled Experiments book, DellaVigna and Pope (expert forecasts of a button-pushing experiment) were not opened.
- Milkman 2021 forecast details (the mean predicted effect of 9.1 was not verified; not saved).
