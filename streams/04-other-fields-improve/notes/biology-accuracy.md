# Stream 04, biology-accuracy: how biology buys accuracy and improves by small rounds

Claims are saved as 04-biology-accuracy-01 to -15 in the claim log. Codes: R1, P6, P8.

## What exists
- **Kinetic proofreading (R1, P8).** Franco and Velazquez (arXiv 2405.10580) give the core result: with N irreversible steps, discrimination goes from e^(E1-E2) to (e^(E1-E2))^N (claim 01). They credit the N=2 case to Hopfield and Ninio, and the first T-cell use to McKeithan (claim 02). I did not open the 1974/1975 originals.
- **Price of accuracy.** Cui and Mehta (arXiv 1703.03398), by simulation, find that more energy or waiting does not always buy accuracy; a "feasible operating regime" sits at intermediate energy (claim 04). Rao et al. (arXiv 1504.02494) give error-time-dissipation trade-offs for several proofreading models (claim 05).
- **Measured efficiency.** Using published rate constants, a thermodynamic-uncertainty analysis (arXiv 1911.04673) finds T7 DNA polymerase close to the energy-precision bound, and the E. coli ribosome about 5 times farther (claim 03). This is the closest measured energy-accuracy comparison I found.
- **Stages of replication fidelity.** A 2018 review (Current Genetics 64:985) says selectivity, proofreading and mismatch repair work in series; proofreading gives "about 10–1000-fold" (claims 06, 07). A wide range from a review, not a new measurement.
- **Affinity maturation (P8).** Zhang and Shakhnovich (PLoS Comput Biol 2010) find an optimum at intermediate selection: too strong a bottleneck, too many lethal mutations. Observed gains are about 100-fold; an earlier model reached 15-fold (claim 08). Desikan and Narendra (arXiv 2002.02642) describe an in vivo affinity ceiling below the 10^13 M^-1 reached in vitro (claim 09). A 2022 Nature study shows selection running at least 191 days with no new antigen, but reports cell counts and mutations, not affinity per round (claim 15).
- **Neutral drift and evolvability (R1, P6).** Bloom et al. 2006 (PNAS): a more stable P450 parent gave beneficial mutants destabilised by up to 14 C, while the marginal parent's improved mutants stayed within 3 C (claim 10). A 2023 synthetic-network study found one mutation can switch phenotype within a neutral network (claim 14).
- **Library size and stringency (P6).** Nov (PLoS One 2013) argues the usual library-size criteria are conservative (claim 11). Alpay and Desai (theory) say greedy selection may not be optimal on rugged landscapes (claim 12).
- **Error threshold.** A quasispecies review (PLoS Comput Biol 2005) defines the threshold above which the fit genotype is lost (claim 13).

## What did not work or is limited
- Kunkel replication numbers (selectivity 10^-4 to 10^-5; mismatch repair about 10^2) come only from a search summary; not saved as claims.
- Gupta and Tawfik 2008: abstract blocked. A trade press summary gives 16 to 44 fold gains for paraoxonase-1; not saved.
- Victora and Nussenzweig reviews, Wagner 2005, and Bloom's Fig. 3A counts were blocked (403 or unreadable).

## Surprises
- Stronger selection and more energy do not reliably give more accuracy in the models (claims 04, 08, 12).
- Extra stability, which looks like a cost, is what makes some beneficial jumps reachable (claim 10).

## Our reading
- The energy price of accuracy is not linear. The cheapest accurate regime is often not the most expensive one (claims 04, 05).
- Rounds of selection pay off only while the population still has variants to select; diversity loss sets the ceiling (claims 08, 09, 12).

## Still open
- Ninio 1975 and Hopfield 1974 originals.
- A measured fold-gain-per-round curve for affinity maturation or directed evolution.
- Gould and Vrba on exaptation: not searched in depth.
- Banerjee, Kolomeisky, Igoshin 2017 original (the Cui-Mehta and TUR papers use its parameters).

## Promising sources not opened
- Kunkel 2009, "Evolving views of DNA replication (in)fidelity", PMC3628614.
- Victora and Nussenzweig 2022, Annual Review of Immunology, doi 10.1146/annurev-immunol-120419-022408.
- Gupta and Tawfik 2008, doi 10.1038/nmeth.1262.
- Bloom et al. 2006, doi 10.1073/pnas.0510098103 (full text via PMC1458665).
