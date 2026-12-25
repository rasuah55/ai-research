# Test plan, written before the first run

**Left open by the research:** nobody has compared, on the 5.6 models, dividing one job against doing it whole at different effort, with everything counted.

**Job:** find small faults planted by a seeded script (`make.py`) in files of Python's own library. Large: 10 files, 20 faults. Small: 3 files, 12 faults. The number of faults is not told. Read and search only, so no comparing with the original.

**Ways:** whole job in one session (Opus 5.6 low, Opus 5.6 medium, Sonnet 5.6 medium); Opus 5.6 medium told to hand all reading to helpers (Haiku 5.5, or Sonnet 5.6); divided by code, one call per file (Opus low, Sonnet medium, Haiku medium); Haiku's lists by file, then Opus low judging only those lines with 12 lines around them.

**Outcome:** planted faults found (right file, within 2 lines); false reports; list-price cost of everything, helpers included.

**Dividing wins** if it finds at least 2 more of 20 for no more money, or as many (within 1) for at most 70% of the money, against the best whole-job way. Anything smaller is "no difference shown". One run each, so only large gaps mean anything. Ceiling: $5; order: large first.
