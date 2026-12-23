# Stream 04, helper spc-tampering: adjusting after every result

## What exists
- Funnel demo (Deming 1986, cited by Minitab): fixed funnel (Rule 1) has variance sigma^2; moving the funnel by the negative of the last error (Rule 2) has variance 2 sigma^2; Rules 3 and 4 are unstable and wander off. Minitab states this without a derivation (claims 04, 04-spc-tampering-04/05).
- Our reading: with aim moved by gain g times the last error, Var = sigma^2 (1 + g^2), so Rule 2 is exactly the doubling and the increase is always >= 1 for iid stable errors. Derived here, not quoted (saved as a separate derived claim, see the claim file).
- Not opened: MacGregor 1990 (JQT 22(4):255-259; HTTP 403, abstract only via search: active control inflates variance, but control toward a target can improve results in some situations); Box and Luceno 1997 book (no chapter text reached); Grubbs 1954 (only secondary sources); Woodall 2000 "Controversies..." (no tampering text reached); Box and Kramer 1992 (only index).

## What works, what does not, when
- Stable iid process: any per-result adjustment adds variance (Rule 2 doubles it). Full compensation is the worst case of this family.
- Drift (IMA(1,1)) and fixed adjustment cost: the cost-optimal policy is a dead band, not per-result adjustment (Box and Jenkins 1963, as restated in arXiv:1912.08337; claims 12-13).
- Harmonic rule (Grubbs) is widely used for setup adjustment; He, Wang and Jiang 2009 report that a generalized version is more robust than EWMA when parameters are uncertain (claim 15).
- Field: Vander Wiel et al. 1992 viscosity control: RMSE 8.62 with no control vs 3.48 with adjustment (1989, n=213). Variance appeared to rise, yet error fell; but a two-step rule scored 6.59 in the same table. Gain choice matters (claims 10-11).

## Control charts in practice
- Shewhart 3-sigma X chart: in-control ARL 370.4 (false alarm about 0.0027 per point). Western Electric rules cut in-control ARL to 94.75 (Palm, cited in arXiv:1007.3225; claim 06).
- Runs-rule designs that re-tune limits to hold alpha at 0.0027 keep ARL about 370 (Mehmood et al., Hacettepe 2021; claim 14). So the false-alarm cost depends on how the limits are set.
- Thor et al. 2007 review: 311 articles screened, 57 empirical studies (1990-2004); 12 benefit, 6 limitation categories; more was reported on benefits than limitations (claims 01-02). No rule-level false-alarm data.

## Human over-adjustment evidence
- Student catapult experiment (Shraim, ASEE 2018): spread of 11.1 in as-is vs 28.1 in when volunteers adjusted to target, reported as 2.5-fold. Small, educational, not a psychology study (claim 09).
- Van Gestel et al. 2015: qualitative meat-plant case; operators must tell tampering from needed intervention (claim 16).
- I found no controlled study of people over-adjusting with a measured effect size.

## Still open
- Exact Western Electric/Nelson false-alarm rates for autocorrelated data (not found).
- MacGregor 1990 numeric results.
- Grubbs 1954 derivation.

## Sources not opened
- Woodall 2000 JQT 32(4):341-378 (typeset.io copy exists).
- Smeds 2021, IJQSS "Deming's tampering revisited" (Emerald, 403): https://doi.org/10.1108/ijqss-03-2021-0041
- Hooftman/Smeds Linkoping dissertation (open): https://liu.diva-portal.org/smash/get/diva2:1639821/FULLTEXT01
- Champ and Woodall 1987 Technometrics 29:393-399.

Note: claim 04-spc-tampering-07 duplicates 06 (same Shewhart number); its number was checked against "0. 0027" in the source. Claim 04-spc-tampering-14 has a derived number range from table cells.
