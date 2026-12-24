# 15. Checking our own findings

**The question.** A script already makes sure that every quote exists in its source. That does not show that the finding *says what the source says*. How often do our helpers misread, does it depend on the model, and which one-line rule for the helpers would have prevented the most mistakes?

**Why it matters.** Every verdict in this project rests on these findings. The answer also decides how much work the cheap model can be trusted with (F1 in `withdrawn/IDEAS.md`), measured on our own work.

**What is known.** In a first check by a second reader, six of ten findings written by a lead needed softer wording. That is one lead's findings on one paper, so it says little about the rest.

## Steps for a round (this one is `r1`)

1. Set up as in `kit/protocol.md`, but you need no plan sections, only `private_words.txt`. Then `python3 tools/track.py set 15 --status running --step "drawing the sample"`.
2. `python3 tools/sample.py draw r1 --packets 8 --streams 01,02,05,08 --seed 7`. Do not open `checks/r1/key.json` before the scoring.
3. Start eight `checker` helpers in one go, in the background, one per packet: "Round r1, packet P."
4. When all are in, `python3 tools/sample.py score r1`. Findings that could not be judged stay open; do not fill them in.
5. For every `wrong` and `not there`, and for six of the `overstated`, open the source yourself and decide who is right, the finding or the checker. Write it down in `checks/r1/notes.md`: the id, who is right, the correct wording.
6. In the same file, at most 250 words: what kinds of mistakes there were, how many of each, and up to three rules of one line each that would have prevented most of them. Only rules that the counts support.
7. Save, set the status to done, and send the closing message: the table, the planted mistakes caught, how often the checkers were wrong themselves, the rules, and the ids that must not be used as they stand.
