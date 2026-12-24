# Finding what normal search misses

## In short

- **AI search mostly fails after finding things.** In 1,243 failed runs, the deciding evidence was [never found in only 23%](https://arxiv.org/abs/2608.05212). The rest had it, or something close, and mishandled it.
- **So the cheapest gain is to open the source, use it and check nothing was left out.** Two agents opened a deciding page in [36 to 46% of runs](https://arxiv.org/abs/2611.30243) when it was the first result.
- **After that, follow references.** Without them, one AI paper finder [lost 23 to 32 points](https://arxiv.org/abs/2501.10120) of what it should find.
- **Other languages matter a lot when the topic is tied to a place, and little for general medicine.**
- **Forums are early and unreliable.** Use them for leads, never as proof.
- **Nothing here needs inventing.** The methods exist. The work is making an AI follow them.

## What this means for the plan

| Idea | Does it hold up? | Verdict | Why |
|---|---|---|---|
| **N1** Forums | For some topics | `change` | Good for new drugs, outages and faults. A forum finding must be confirmed elsewhere before it counts. |
| **N2** Beyond English | Where the topic is local | `keep`, with a trigger | One medical topic had [97% of its trials](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3816048/fullTextXML) only in local databases. In 59 other reviews, leaving out non-English work [changed no conclusion](https://www.pubmed.gov/31698064/). |
| **N3** Obscure primary sources | Yes | `keep` | References and citations found [51% of one large review's sources](https://pmc.ncbi.nlm.nih.gov/articles/PMC1283190), planned searching 30%, personal contacts 24%. |
| **E2** Knowing when to stop | Only roughly | `change` | Stop on needs met, not on a feeling. Lawyers believed they had found 75%. [They had 20%](https://homes.luddy.indiana.edu/donbyrd/Teach/I548Site-Fall07/Blair+Maron_FulltextIREval.pdf). |

## The procedure, on one page

Any AI research session can follow this. Steps marked *ours* are judgment, not measured.

1. **List what the answer needs:** three to seven facts, and what would prove each. Keep the list open while searching. A list of open sub-questions cut wrong answers with missing evidence [from 382 to 234](https://arxiv.org/abs/2610.21184).
2. **Search the whole question first, then its parts.** Split queries came back with nothing relevant in [3.5 to 12% of cases, whole questions in under 1%](https://arxiv.org/abs/2606.08577).
3. **Open every deciding page.** A search snippet is not a source.
4. **Let the results choose the languages.** From the first good pages, note where the thing happens, and who makes, regulates or records it. If any of them works in another language, take their own word for the topic from their own page, and search again with it. Skip this if the topic isn't tied to a place. *Ours: no study has tested choosing languages this way.*
5. **Follow references both ways** from the two or three best sources: what they cite, and what cites them. This added something in [45 of 47 studies](https://orca.cardiff.ac.uk/168882/1/bmj-2023-078384.full.pdf), but is [not enough alone](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621532).
6. **Forum step, only if the topic is under a year old,** or is about faults, outages or side effects. Note how many separate people say it, and since when. Then look for it in a second kind of source.
7. **If harm or money is at stake, look for the official record:** registers, regulators, court files, full reports. Published papers left out [64% of the side effects](https://pmc.ncbi.nlm.nih.gov/articles/PMC5029817) listed in the unpublished versions of the same studies.
8. **Trace each deciding claim to its first source,** and count origins, not pages.
9. **Stop** when every item in step 1 has an opened source, or after [five useless results in a row](../13-does-it-work-when-to-stop/report.md) on an item. Let code count.
10. **Before writing, go back over everything retrieved.** Agents left out records they already had in [29 of 81 runs](https://neurips.cc/virtual/2026/172648).
11. **Say what wasn't found, and where you looked.** If it still matters, ask someone in the field. In one review, 24% of the sources [came only from experts](https://pmc.ncbi.nlm.nih.gov/articles/PMC28735).

## Where to look

Access as of 24 December 2026.

| Place | Good for | How to reach it | Trap |
|---|---|---|---|
| [Hacker News](https://github.com/HackerNews/API) | Software, tools, outages | Free, no key, no rate limit. Text search [through Algolia](https://hn.algolia.com/api) also needs no key (we tried it) | Loud, technical crowd |
| [GitHub issues](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api.md) | Faults in software | Free: 60 requests an hour, 5,000 with a token. [Search](https://docs.github.com/en/rest/search/search): 10 a minute, 30 with a token | At most 1,000 results a search |
| [Stack Exchange](https://apis.io/rate-limits/stackexchange/stackexchange-rate-limits/) | Known problems and fixes | Free: 300 a day, 10,000 with a key | Limits are from an outside page |
| [Mastodon](https://docs.joinmastodon.org/api/rate-limits/), [Lemmy](https://join-lemmy.org/docs/contributors/04-api.html) | Smaller communities | Mastodon: 300 calls per 5 minutes by default. Lemmy limits each internet address | Small and uneven |
| [YouTube comments](https://developers.google.com/youtube/terms/developer-policies) | Products, how-to | A key from a Google account: [100 searches a day, 10,000 units for the rest](https://developers.google.com/youtube/v3/getting-started) | Most data may not be kept over 30 days |
| [Reddit](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) | Drugs, products, health | Needs approval | AI use is barred without permission |
| [X](https://docs.x.com/x-api/getting-started/pricing.md) | Breaking events | $0.005 per post read | Paid |
| [Discord](https://support-dev.discord.com/hc/en-us/articles/8563934450327), [app store reviews](https://developers.google.com/android-publisher/reply-to-reviews) | Your own app | Google Play: only your own app's reviews, from the last week. Discord: no scraping | No use for research |
| Trial registers | Unreported trials | Free | Extra trials in [63% of reviews, usable results in 20%](https://pmc.ncbi.nlm.nih.gov/articles/PMC10087877/), and the average didn't move |
| Google Scholar | Forward citations | Web page only | Its export held [none of 84 reports](https://www.doi.org/10.1371/JOURNAL.PONE.0138237) found by hand on websites, though 61 turned up when looked for one by one |

## Forums: how early, how right? (N1)

| Topic | Result |
|---|---|
| New street drugs | Reddit first for [7 of 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC8671170), by 8 months to over 4 years |
| Outages | Users first in [84% of matched cases](https://uptimerobot.com/reports/status-page-reporting-2026/), but only 19 cases matched, and 89% of reports matched nothing. A company's own study |
| Product recalls | For [45% of products](https://arxiv.org/abs/1703.00518), a classifier flagged a review about a safety hazard before the recall |
| Side effects, medical forums | Up to 38% of shared signals earlier, [half or more missed](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6280030/fullTextXML) |
| Side effects, Twitter and Facebook | [No better than chance](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6223695/fullTextXML) |
| Cause of the 2019 vaping injuries | Reddit [wasn't first](https://pmc.ncbi.nlm.nih.gov/articles/PMC8728682) |

Forums are filling with AI text, unevenly. By one [detector's count](https://arxiv.org/abs/2412.18148) it made up 37% of Medium in October 2024, and 2.45% of Reddit comments in July 2024. On Quora it peaked at 39% in August 2023 and was near 20% by October 2024. An estimated [11 to 15% of shop reviews](https://assets.publishing.service.gov.uk/media/6447c00c529eda000c3b03c5/fake-online-reviews-research.pdf) in three categories were fake.

## Other languages (N2)

- For conservation, reading 16 languages [widened the places covered by 12 to 25%](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8496809/fullTextXML), with weaker studies on average.
- In ecology, leaving out one language [changed the result in two of four](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7381574/fullTextXML) pooled analyses.
- Citations rarely lead there. Non-English conservation papers had [a median of zero](https://ecoevorxiv.org/repository/object/7916/download/14941) citations from English work. So step 5 won't replace step 4.
- **How to search:** six of ten search models that understand many languages [beat keyword search over translated pages](https://arxiv.org/abs/2511.14758). The weaker four didn't. Mixing three good ones was the best first pass, and strong re-ranking improved it further.
- **Expect worse answers.** Agents lost [16 to 23 points](https://arxiv.org/abs/2606.15345) when the evidence wasn't in English, and still 4 to 13 when handed the right pages. So quote the original line beside its translation.
- A chatbot asked in another language still [ran some searches in English in 78% of sessions](https://docs.peec.ai/research/chatgpt-searches-in-english.md) (a company's data). It may not go the other way unless told to.

## Where AI search agents fail

| Stage | Measured |
|---|---|
| Not looking | Evidence never retrieved in [22.8%](https://arxiv.org/abs/2608.05212) of failed runs |
| Not opening | Deciding source opened in [36 to 46%](https://arxiv.org/abs/2611.30243) of runs even when it was the first result, 8 to 32% otherwise. Handing over the passage raised accuracy by 26 and 57 points |
| Not noticing | Supporting evidence used within three rounds [under a third of the time](https://arxiv.org/abs/2605.28721) |
| Not reporting | Records already found were left out in [29 of 81 runs](https://neurips.cc/virtual/2026/172648) |
| Full tables | The best agents completed [about 5%](https://arxiv.org/abs/2508.07999), mostly through missing entries |

More searching isn't the cure. Models ran [70.5% more searches than needed](https://arxiv.org/abs/2601.05503), and the first one gave the largest gain.

## How much is still unfound?

**The overlap trick.** Run two separate searches. If A finds 20 useful sources, B finds 15, and 10 are in both, about 30 exist and 5 are still missing. Our own [simulation](analysis/how_much_is_left.py), with 100 sources that really exist:

| Case | Found | Estimate |
|---|---|---|
| Two independent searches | 64 | 98 |
| Half easy to find, half hard | 55 | 64 |
| 40 that neither can reach | 50 | 60 |
| Each search favours a different kind | 73 | 212 |

**So:** two similar AI searches give a number that is far too low, because both miss the same things. Use it as "at least this many are missing". In a real review it gave [very different answers](https://abstracts.cochrane.org/2009-singapore/number-needed-read-are-capture-recapture-techniques-feasible-searching-literature) depending on the formula. *Wrong if* your two searches really are independent.

**Stopping rules.** "Stop after 50 useless in a row" [missed its target in 39% of cases](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7700715/fullTextXML). Of 15 rules tested on 81 reviews, [one always held](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12825451/fullTextXML), by stopping late. If missing one item is unacceptable, nothing replaces reading on.

**Two different "stop" rules.** Five useless results in a row is right for a question that needs one good answer. It is wrong for "find them all".

## Checking a source

- **Leave the page and see what others say about it.** [Professional fact checkers](https://www.hendrix.edu/uploadedFiles/Academics/Faculty_Resources/Teaching_and_Learning/EvaluatingDigitalInformation.pdf) did this and beat historians. Taught to people it [helps at once](https://epub.ub.uni-muenchen.de/129131/1/1-s2.0-S104160802500158X-main.pdf). In [one trial](https://www.psychologicalscience.org/journals/psychological-science/09567976261453813/) the lead over untrained people was gone after two weeks, because both groups had improved. For an AI, write it into the procedure.
- **Copies are not confirmation.** Reworded copies of one false page made an agent publish it [83% of the time instead of 71%](https://aclanthology.org/2026.emnlp-main.509.pdf), as much as pages that looked independent. When several pages led back to one weak source, seven of twelve models presented it as established in [29 to 96% of cases](https://arxiv.org/abs/2611.38579). The three Claude models did so in 0 to 2%.
- **Open what is cited.** About [one in six citations](https://peerreviewcongress.org/abstract/quotation-inaccuracy-in-medicine-a-systematic-review-and-meta-analysis/) in medical journals didn't match the paper cited.

## Open and unverified

- Whether "let the results choose the language" works. A test: 20 questions tied to a place, with and without step 4, counting deciding sources found.
- No study measures forum signals for the general "what's new" questions a news scan asks.
- Access rules change often. Check the page before building on one.
- Sixteen of 79 findings are marked `reported`.
- A second reading judged 46 statements: 72% right, 24% overstated, 4% not in the source. Every fault it found is fixed here.
