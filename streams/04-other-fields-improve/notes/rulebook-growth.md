# Rulebook growth and pruning (helper: rulebook-growth)

Claims file: streams/04-other-fields-improve/claims/rulebook-growth.jsonl (claims 04-rulebook-growth-01 to -16).

## What exists

- **Dutch higher-education rules, 1960-2004** (claims 01, 02, 03): frequent amendments rarely suspended rules, so the stock barely changed. Rule births follow a reversed U in density (density b=0.008, squared b=-0.003, both p<.001; peak about 1,352,000 in the observed range). Schulz (1998) sorting is cited but the claim wording is weak.
- **US Code of Federal Regulations** (claim 08): printed pages rose from 54,834 (1970) to 186,644 (2020) and 188,343 (2021), about 3.4 times the 1970 level (Our reading, from the official Federal Register table).
- **Wikipedia policy norms** (claims 06, 07, 15, 16): Keegan's norm network shows over 80% of policy pages existed by the March 2007 peak, and over half were created by May 2005, when the population was under 20% of its peak. The paper reports no normative revolutions.
- **Stale software flags** (claims 04, 05): DoorDash reports about 2,300 new flags created per month, and an LLM agent produced removal PRs for 45 of 50 stale flags (90%). Both are a 2026 vendor preprint; the Piranha comparison is argued, not run.

## What works, what doesn't, and when

- **Sunsets work when they force a review.** Idaho's 2019 lapse and streamlined reauthorization removed about 1,800 pages, about 20% (claim 09).
- **Sunsets are weak as a general tool.** A synthetic-control study of US state sunsets found limited effects for rule-based and executive-led sunsets; only Tennessee was robust. The larger difference-in-differences estimate applies only to agency-based sunsets and is contested (claim 10).
- **One-in-one-out offsetting leaks.** In the UK 2010-2019 scheme, 55.58% of relevant statutory instruments were out of scope and 25.81% were excluded (claim 11). Of 2,362 excluded instruments, 48.56% had no impact assessment, and burden reduction declined over time (claim 12).
- **Precedent decays in theory only.** Landes and Posner and Ehrlich and Posner model rules as aging faster than standards (claims 13, 14). We did not find a measured half-life.

## What surprised us

The Dutch density curve implies rule creation slows as the stock grows, so the stock may plateau rather than grow without limit (Our reading). The UK offsetting results suggest the rule is applied to the cases that are easy to count.

## Counter-evidence and caveats

Claim 03 wording is muddled. Claim 06's number field ("100") was flagged as not in the source; the paper says "one-hundred", so the claim is supported but the number needs checking. The Coffey, McLaughlin and Peretto critique (Nature Humanities and Social Sciences Communications, 2024) was opened but no claim has been saved from it. It warns that CFR page counts overstate regulation because they include non-regulatory text.

## Still open

- No measured review rate for US federal sunset provisions.
- No measured precedent half-life in common law.
- No measured retirement rate for Wikipedia policy pages (claim 07 reports none).
- Whether feature-flag persistence (about 25% over eight years, cited inside claim 04's paper) holds up.

## Sources not opened

- March, Schulz and Zhou, "The Dynamics of Rules" (book).
- Keegan and Fiesler 2017, ICWSM: ojs.aaai.org 14899 and 19297 returned bot-check or 403.
- Halfaker 2013 and Butler, Joyce and Pike 2008 (Wikipedia policy growth).
- Ranchordas, sunset book (Tilburg PDF returned 403).
- OECD 2019 one-in-one-out and OECD 2024 offsetting (ilibrary 403).
- Coffey, McLaughlin and Peretto (SSRN 2869145, 403).
- Hwang and Shaw, "Rules and Rule-Making in the Five Largest Wikipedias" (ICWSM 2022): https://par.nsf.gov/servlets/purl/10348348. Opened; grep matched its abstract on rule-making similarity across five editions, but no growth or removal figures were extracted.
- "Do Rules Breed Rules?" (tandfonline, 403).
