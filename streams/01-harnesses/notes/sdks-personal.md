# Stream 01, helper sdks-personal: SDKs and long-running personal agents (as of 2026-12-23)

Claims are saved in `tools/claim.py` under 01-sdks-personal-01 to -31. Registry facts are from PyPI/npm JSON, not from a source with a quote.

**What exists.** Eight SDKs/frameworks (Claude Agent SDK, OpenAI Agents SDK, LangGraph with Deep Agents, PydanticAI, Google ADK, smolagents, Mastra, Microsoft Agent Framework) all ship recent releases (Dec 2026 uploads on PyPI, Mastra on npm). Personal agents: OpenClaw (npm 2026.12.18, MIT; a PyPI package named `openclaw` is unrelated), Hermes Agent (MIT, PyPI 0.19.0 dated 2026-07-20), Letta (PyPI 0.34.12 dated 2026-10-12, so it is the oldest in the set).

**Ready-made features (vendor READMEs; not tested).**
- Crash resume: LangGraph (claim 03), PydanticAI with Temporal (30), Mastra suspend/resume (26), Microsoft Agent Framework checkpointing (28), Letta persists all state in a database (31). Deep Agents builds on LangGraph checkpointing (01).
- Subagents on different models: Hermes exposes per-subagent provider and model (18). Deep Agents has sub-agents with isolated context (02). Pure-SDK subagent model mixing was not confirmed for the others.
- Permission gates: Claude Agent SDK allow-lists and `can_use_tool` (05); Mastra and LangGraph approval pauses (03, 26).
- DeepSeek: smolagents example uses DeepSeek-R1 through providers (07); Hermes has a DeepSeek provider row (24). OpenClaw's provider page does not list DeepSeek by name, so it is probably reached through a custom base URL. Not confirmed.

**What an outsider measured.**
- arXiv 2604.16646 (22 frameworks, one model GPT-5.2, BBH/GSM8K/ARC): 12 consistent frameworks ran 0.14–0.18 cents per task. OpenAI Agents SDK and PydanticAI were about 0.19–0.20 cents on BBH; Google ADK 0.15 (claims 10–14). Some frameworks failed on orchestration (retries, context growth), not reasoning (15). Mastra failed on BBH in that table (13). GSM8K averaged 44% against about 90% on BBH and ARC (14).
- arXiv 2606.05670 (GPT-4.1, ten benchmarks): multi-agent designs cost 1.39x to 4.34x the tokens of a single agent, and two of them lost accuracy (16).
- arXiv 2611.35886 (SudoBench): four OpenClaw-lineage runtimes give the model no sender-authority context; joint pass 5.8%, rising to 49% with source labels (17, 18).
- arXiv 2612.23098: OpenClaw has hundreds of CVEs by March 2026 (20).
- arXiv 2608.00009: its MemGPT-style adapter, not Letta's code, reached 0.783 Recall@5 with 178 resident tokens (26, 27). This is a reimplementation.

**Surprises.** The cost differences between SDKs are small with the same model; the harness matters mostly for failures. Google ADK's PyPI record shows version 2.17.1 and a 1.40.0 file uploaded a day later; we did not settle which line is current.

**Still open.** No outsider test of crash recovery across these tools. No test of cheap workers (DeepSeek) under any SDK. No GitHub API access in this session, so star counts and last push dates were not checked. Claim 15's "3.05 points" is our subtraction (79.70 minus 76.65). Claim 30 also says the same code runs with or without Temporal, which the quote does not show.

**Sources not opened.**
- LangGraph durable execution: https://docs.langchain.com/oss/python/langgraph/durable-execution
- Deep Agents: https://docs.langchain.com/oss/python/deepagents/overview
- Letta sleep-time compute: https://letta.com/blog/sleep-time-compute
- Hermes memory docs: https://hermesagent.com/docs/user-guide/features/memory
- MultiVerse harness benchmark: https://arxiv.org/abs/2611.37957
- SnapClaw permission control: https://arxiv.org/abs/2612.16134
- ToolRoute (OpenClaw-style runtimes): https://arxiv.org/abs/2612.19969
- LangChain vs LangGraph taxonomy (TechRxiv): https://www.techrxiv.org/doi/pdf/10.36227/techrxiv.175695645.52670060/v1
- Mastra ee/ licence terms: https://raw.githubusercontent.com/mastra-ai/mastra/HEAD/README.md
