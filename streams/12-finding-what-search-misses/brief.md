# 12. Finding what normal search misses

Plan sections to read (private kit, `plan.md`): Part 2 sections 7A, 7B and 8.

## Scope
Method only. The person has a search tool of their own, and it is out of scope: do not design features for it, fix it or test it. What you find should be usable by any AI research session.

## Your questions (idea codes N1, N2, N3, E2)
1. **N1. Forums and discussions** for fast-moving topics that studies and news are slow to cover. Which places carry real signal, how to reach them today (access rules, APIs, archives, cost, terms), how to weigh what they say (one loud user against many, planted posts, AI-written posts), and what is known about how early and how accurate forum signals are compared with later studies (for example in drug side effects, product faults, outages, outbreaks).
2. **N2. Beyond the English-language internet.** How to find that the best evidence sits in another language, without choosing the language beforehand: the results should choose. Methods and measured results in cross-language retrieval, how much evidence is missed by English-only searching (systematic review research has measured this), translation quality for search terms, regional search engines and databases. Important: the person does not want example languages named in the method or in any instructions you write. Refer to "other languages" and let the procedure discover them. In evidence you may state which languages a study covered.
3. **N3. Paths to obscure primary sources,** and knowing when a search has gone far enough. Citation chasing forwards and backwards, what librarians and information specialists do, investigative and open-source intelligence methods, patents, court records, government documents, grey literature, archives, theses, datasets, standards. How often does each path find what keyword search misses (measured)?
4. **How AI search agents miss things.** Benchmarks from 2025 and 2026 on wide search, deep search and evidence missed. Where do they fail: not looking, not opening, not noticing, not reporting?
5. **Theory of searching.** Information foraging, berrypicking, optimal stopping, capture-recapture (estimating how much is still unfound from the overlap between two independent searches), saturation, recall estimation in legal discovery and systematic reviews, screening with active learning and its stopping rules.
6. **Checking a source.** Finding the first source of a claim, spotting circular citation, lateral reading, spotting AI-written content farms.

## Start from (open these first, then go wider)
2606.08577; 2508.07999 WideSearch; 2610.21184 (true title "Beyond Retrieval Failure: Understanding Why LLMs Miss Evidence in Multi-Hop RAG"); the TARCiS statement on citation searching; Haddaway and others on citation chasing and on grey literature; Wright and others on citation searching in reviews; the Cochrane handbook's search chapter; Pirolli and Card on information foraging; Bates on berrypicking; Wineburg and McGrew on lateral reading; research on technology-assisted review.

## Special outputs
In the report: (a) one search procedure on a single page that any AI research session can follow, step by step, with the point at which it chooses languages from results, the forum step, the citation-chasing step, and the stop rule, each step tied to evidence; (b) a table of places to look: what it holds, how to reach it from an AI session today, cost, and trap; (c) a worked capture-recapture example in code and an honest note on when it misleads; (d) a verdict on N1, N2 and N3: is there anything left to invent, or is it a matter of using known methods?
If a judgment is hard, start one Opus helper for it and say why.

## Neighbours, so work isn't repeated
01 Harnesses people have built. 02 AI that improves itself. 03 Improvement by repetition in maths and computer science. 04 How every other field improves itself. 05 Shrinking what AI models carry. 06 Compression everywhere else. 07 Several models on one job. 08 A strong brain directing cheap workers. 09 Skills: choosing, loading, indexing, ordering. 10 Decision models and cheap scoring. 11 Psychology and sociology. 12 Finding what normal search misses (this one). 13 Knowing whether it works, and when to stop. 14 Choosing the proof before the work.

