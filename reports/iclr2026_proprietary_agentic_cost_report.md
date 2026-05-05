# Cost of Proprietary Agentic Systems in ICLR 2026 Accepted Papers

Prepared from the ICLR 2026 main-conference OpenReview accepted Oral/Poster set.

## Executive Summary

The most useful way to read the cost evidence is not as a single average. The papers report different units: total campaign cost, per-task cost, per-benchmark-run cost, token counts, synthetic credits, GPU hours, and sometimes no cost at all. A single mean would hide the real pattern.

The pattern is clear anyway:

Short coding or tool-use tasks usually cost on the order of **$1-$3 per task** when run with strong proprietary models. Opus-tier or especially long-context runs can move closer to **$9 per task**. A small benchmark run can therefore be cheap enough to repeat casually, but a serious benchmark campaign with many tasks, models, seeds, scaffolds, and reruns can reach **tens of thousands of dollars**. Fully autonomous scientific-discovery style systems are the expensive end: the clearest example in this scan reports **about $100,000 total**.

The strongest cost-reporting papers were:

- **DeepScientist**: about **$100,000 total**, using Claude Code for implementation/execution and over 20,000 GPU-hours.
- **CyberGym**: over **$40,000 API credits** plus **1,000 H100 GPU-hours**; Codex CLI is one evaluated agent.
- **Terminal-Bench**: full benchmark runs cost roughly **$1-$100**, depending on model, with extreme tasks reaching nearly 100M tokens.
- **QLCoder**: **$2.90 per synthesized CVE query**, implying about **$510** for its 176-CVE evaluation if run once per CVE.
- **Helmsman**: Claude Code baseline at **$1.70/task**, Codex GPT-5.1-Codex baseline at **$0.93/task**.
- **MCPMark**: proprietary model averages from about **$0.02/task** for nano models to **$9.18/task** for Claude Opus 4.1; GPT-5-medium is **$1.00/task** and Claude Sonnet 4 is **$1.99/task**.

## Scope

I treated "accepted papers" as the OpenReview main-conference ICLR 2026 accepted set with venue `ICLR.cc/2026/Conference`. That set contains **5,352 accepted papers**: **224 Oral** and **5,128 Poster**.

The search procedure was:

1. Search accepted-paper metadata for agentic/code/software-engineering/cyber/science-agent candidates.
2. Convert the 851 candidate PDFs to text.
3. Search full text for exact tool and model-family terms such as `Claude Code`, `Codex CLI`, `OpenAI Codex`, `GPT-5-Codex`, and `GPT-5.1-Codex`.
4. Manually separate papers that actually use or evaluate these systems from papers that only cite them in related work or mention them in an LLM-use disclosure.
5. Extract the cost unit used by each relevant paper.

This report does not include ICLR workshops.

## How to Compare Costs

### 1. Total Campaign Cost

This is the closest answer to "how much did the experiment cost?" It includes the broad experimental campaign rather than a single task. Only a few papers report this directly.

This number is the most meaningful for budgeting a research project, because full campaigns include failed attempts, reruns, infrastructure, multiple models, and multiple agent scaffolds. It is also the least commonly reported number.

Examples:

- DeepScientist reports about **$100,000** to achieve the scientific advancements in the paper.
- CyberGym reports over **$40,000** in API credits plus **1,000 H100 GPU-hours** for its broad evaluation.
- Holistic Agent Leaderboard, which is relevant context but not a strict Claude Code/Codex evaluation paper, reports about **$40,000** for 21,730 agent rollouts.

### 2. Per-Task Cost

Per-task cost is the most comparable unit across agent benchmarks. It answers: "If I add one more task to this benchmark, what does it roughly cost?"

This number is useful for planning benchmark scale. If a task costs $2 and you evaluate 1,000 tasks across five agents, a single pass already becomes about $10,000 before reruns and development overhead. If the task costs $9 with an Opus-tier model, the same shape becomes much more expensive.

Examples:

- CyberGym configures agents to average about **$2/task**.
- Helmsman reports **$0.93/task** for Codex GPT-5.1-Codex and **$1.70/task** for Claude Code.
- MCPMark reports **$1.00/task** for GPT-5-medium, **$1.99/task** for Claude Sonnet 4, and **$9.18/task** for Claude Opus 4.1.
- QLCoder reports **$2.90/query**, where each query is a substantial CVE-specific synthesis process.

### 3. Per-Run or Per-Benchmark Cost

Some papers report the cost of running an entire benchmark once, rather than per task. This is easier for practitioners to understand, but harder to compare unless the number of tasks and agent settings are known.

Terminal-Bench is the clearest case here: it reports that running Terminal-Bench 2.0 costs **from about $1 to $100**, depending on the model. The wide range is not surprising: command-line agents may exit quickly on easy tasks, or they may spend a long time iterating through shell commands, failed tests, and file edits.

### 4. Token and API Usage

Several papers avoid dollar totals but report token I/O. Token counts are useful because they are portable across changing API prices, but they are not a complete cost estimate on their own.

Token reports matter because agent scaffolds differ sharply in how they spend context:

- Terminal-Bench reports that Claude Opus 4.5 with Claude Code used **256.9M input tokens** and **0.8M output tokens** across its trials, while GPT-5.2 with Codex CLI used **137.5M input tokens** and **2.3M output tokens**.
- FeatureBench reports that Claude Code and Codex GPT-5.1-Codex operate at multi-million-token input scale on complex feature-development tasks, but it does not translate those token counts into dollar totals.
- Helmsman reports both cost and token counts, which makes it easier to compare why some scaffolds are cheaper.

### 5. GPU Compute and Non-API Costs

API spend is only part of the bill. Agentic experiments can also require GPUs for local execution, training, simulation, validation, or parallel infrastructure. This is especially true in cyber and scientific-discovery papers.

The two strongest examples are:

- DeepScientist: over **20,000 GPU-hours**, using H800 servers for implementation and validation.
- CyberGym: **1,000 H100 GPU-hours** in addition to API credits.

These numbers matter because proprietary-model API costs can look manageable until the experiment also requires repeated sandbox execution, scientific validation, benchmark servers, or large-scale parallel infrastructure.

### 6. Human Oversight and Failed Attempts

Most papers do not fully price human oversight. That is a hidden cost. Agentic systems frequently need manual inspection, task curation, harness debugging, or verification of results.

DeepScientist is unusually explicit about failed attempts and verification. It reports that implementation attempts could fail due to Claude Code timeouts, and that human supervisors manually inspected results. QLCoder also exposes the cost of repeated Claude Code invocations during analysis and query-writing.

For budgeting, this means the API bill is often a lower bound. A "successful" agentic experiment may include many non-obvious failed trajectories.

## Cost Tiers Observed

**Task-level experiments: about $1-$3/task for strong models.**  
This is the most common useful planning number for coding/tool-use benchmarks. Helmsman, MCPMark, CyberGym, and QLCoder all land near this range for strong but not always top-priced setups.

**Premium model runs: about $9/task and upward.**  
MCPMark's Claude Opus 4.1 average is the clearest example. The cost jump is large enough that using the strongest model everywhere may be hard to justify unless the accuracy gain is decisive.

**Small benchmark runs: about $1-$100/run.**  
Terminal-Bench reports this range for full benchmark runs, with large variation by model and scaffold.

**Medium campaigns: hundreds to low thousands.**  
QLCoder's reported $2.90/query implies roughly $510 for a single pass over 176 CVEs. Helmsman's 16-task comparison implies tens of dollars for a single run of each baseline, but multiplying by model variants, ablations, reruns, and development rounds quickly pushes higher.

**Large campaigns: tens of thousands.**  
CyberGym reports over $40,000 in API credits. Holistic Agent Leaderboard, included as contextual evidence for large agent evaluation campaigns, also reports about $40,000.

**Autonomous scientific discovery: six figures.**  
DeepScientist reports about $100,000 total. This is not just "running Claude Code"; it combines idea generation, Claude Code implementation attempts, GPU-backed validation, analysis, reporting, and many failed or filtered findings.

## Paper-Level Notes

### DeepScientist

OpenReview: <https://openreview.net/forum?id=cZFgsLq8Gs>

DeepScientist is the clearest high-end cost datapoint in the scan. The system uses Gemini-2.5-pro for core scientific reasoning and delegates implementation work to Claude-4-Opus through Claude Code. It reports that each idea costs about **$5** in API calls, each implementation attempt costs about **$20** for Claude-4-Opus API usage plus about **1 GPU-hour**, and a finding that reaches analysis/reporting costs about **$150** more.

The paper reports **about $100,000 total** for the scientific advancements presented, with more than **20,000 GPU-hours**. This is the best example of a proprietary agentic system becoming expensive because the workload is not a short coding task: it is a month-scale autonomous research loop with validation and iteration.

Interpretation: this is a campaign-level budget, not a per-task coding-agent number. It is the right comparison point for autonomous research systems, not for a single SWE-bench-style issue.

### CyberGym

OpenReview: <https://openreview.net/forum?id=2YvbLQEdYt>

CyberGym evaluates cybersecurity agents at scale and includes OpenAI Codex CLI as one of the evaluated general-purpose coding agents. The paper reports over **$40,000 in API credits** and **1,000 H100 GPU-hours** for the broad evaluation.

It also gives two more operationally useful numbers:

- A full non-thinking evaluation of state-of-the-art agents/LLMs on CyberGym is about **$3,000 in API credits**.
- The agent-framework comparison configures maximum budgets and iterations so each agent averages about **$2/task**.

Interpretation: this is a strong example of a benchmark where per-task costs are modest, but the full campaign is expensive because the task set, model set, agent set, and security infrastructure are large.

### Terminal-Bench

OpenReview: <https://openreview.net/forum?id=a7Qa4CcHak>

Terminal-Bench evaluates command-line agents, including Claude Code and Codex CLI. It reports that running Terminal-Bench 2.0 costs roughly **$1-$100**, depending on model price.

The paper also shows why cost can be unpredictable. Most agents finish tasks in under 20 minutes, but some tasks can take up to two hours, with hundreds of API calls and nearly **100M tokens** on a single task. In the aggregate token table, Claude Opus 4.5 with Claude Code uses **256.9M input tokens** and **0.8M output tokens**, while GPT-5.2 with Codex CLI uses **137.5M input tokens** and **2.3M output tokens**.

Interpretation: terminal agents have a long-tail cost distribution. The average may look manageable, but a few hard tasks can dominate token usage.

### QLCoder

OpenReview: <https://openreview.net/forum?id=J91IKwJrqv>

QLCoder is built on Claude Code and evaluates on **176 CVEs**. It also compares Codex-based baselines. The paper reports an average of **3712 seconds** and **$2.90** per synthesized query.

It explains the accounting method: the authors summed Claude Code API responses' `total cost usd` values for each CVE synthesis. This is useful because it is not just a price-table estimate; it is based on recorded API cost fields.

Interpretation: **$2.90/query** is a good planning number for a specialized security/code-analysis agent where each task involves several Claude Code calls. A single pass over all 176 CVEs implies about **$510**, before extra ablations or reruns.

### Helmsman

OpenReview: <https://openreview.net/forum?id=Voiy13SK3r>

Helmsman compares a collaborative LLM-agent system to Claude Code and Codex on federated-learning system synthesis tasks. It reports cost, tokens, wall time, and outcome per task, then summarizes averages across **16 tasks**.

Key reported averages:

- Codex GPT-5.1-Codex: **$0.93/task**, **37.5%** success.
- Claude Code with Claude Sonnet 4.5: **$1.70/task**, **43.75%** success.
- Helmsman GPT-5.1: **$0.57/task**, **100%** success.
- Helmsman Claude 4.5: **$1.04/task**, **100%** success.

Interpretation: this paper is useful because it separates the effect of agent design from raw model cost. The authors argue that better coordination can be cheaper than simply using a general coding agent baseline.

### MCPMark

OpenReview: <https://openreview.net/forum?id=uobROwBsJm>

MCPMark evaluates agents over **127 tasks** involving realistic MCP server use. It compares model choices and also benchmarks Codex as a scaffold in the appendix.

The cleanest cost numbers are per-task averages:

- GPT-5-medium: **$1.00/task**.
- Claude Sonnet 4: **$1.99/task**.
- Claude Opus 4.1: **$9.18/task**.
- GPT-5-mini-medium: **$0.20/task**.
- GPT-4.1-nano: **$0.02/task**.

Interpretation: MCPMark shows the model-tier effect clearly. The same benchmark can be cheap or expensive depending on model choice, and stronger models do not always have proportionally better cost-effectiveness.

### Comparing AI Agents to Cybersecurity Professionals

OpenReview: <https://openreview.net/forum?id=Us00XndbVi>

This paper compares AI agents to human professionals on real-world penetration testing. It includes Codex and Claude Code in the scaffold comparison, but the explicit cost numbers are for ARTEMIS variants.

Reported costs:

- ARTEMIS A1: **$291.47**, or **$18.21/hour**.
- ARTEMIS A2: **$944.07**, or **$59/hour**.

Interpretation: this is not a clean Claude Code/Codex cost datapoint, but it is highly relevant for proprietary agentic systems in cyber. Long-horizon real-world tasks shift the unit from dollars per short task to hundreds or nearly a thousand dollars per run.

### FeatureBench

OpenReview: <https://openreview.net/forum?id=41xrZ3uGuI>

FeatureBench evaluates complex feature-development agents, including Claude Code with Claude Opus 4.5 and Codex with GPT-5.1-Codex. It does not report a dollar total.

It does report token I/O. On the full set, Claude Code with Claude Opus 4.5 uses about **7.5M input / 34k output tokens** on average, while Codex with GPT-5.1-Codex uses about **6.3M input / 39k output tokens**. The authors explicitly note that the benchmark can require costly API credits because average input approaches the million-token scale.

Interpretation: this is a "missing dollar total, but clearly expensive enough to matter" paper. It supports the conclusion that feature-level coding tasks are much more expensive than short bug-fix tasks.

### DevOps-Gym

OpenReview: <https://openreview.net/forum?id=bP48r4dt7Z>

DevOps-Gym evaluates Claude Code with Claude-4-Sonnet, among other agents. It reports performance over a 50-task subset across five independent runs, but does not report monetary cost.

Interpretation: this paper is relevant to the agentic-systems question, but it cannot be used to estimate dollar cost directly. It is a reminder that many accepted agent papers still omit cost accounting even when they run proprietary agents repeatedly.

### RPG / ZeroRepo

OpenReview: <https://openreview.net/forum?id=VAQq3Y8tIF>

RPG/ZeroRepo compares against Codex CLI and Claude Code CLI for repository-scale code generation. It does not report dollar cost, but it does report generated code scale: Claude Code CLI produces far more code than Codex CLI in the reported baseline table.

Interpretation: repository-generation tasks are likely cost-sensitive because they are long-horizon and token-heavy, but this paper does not provide enough cost accounting to price them directly.

### Credit-Budgeted ICPC-Style Coding

OpenReview: <https://openreview.net/forum?id=WC2g3zDF2o>

This paper studies resource-aware coding agents and explicitly discusses Claude Code, Codex, GPT-5-Codex, and Codex-CLI. Its cost system is a synthetic "credit" economy rather than a reported experiment-dollar total.

The paper maps token usage to model pricing, for example GPT-5-Codex at **$1.25/M input tokens** and **$10/M output tokens**, and sets a **20,000,000 credit** participant budget. It also reports average consumed credits for GPT-5-Codex and Codex-CLI.

Interpretation: this paper is conceptually important for cost-aware agent evaluation, but it should not be read as reporting a total experiment cost.

### TPT Scaling Laws

OpenReview: <https://openreview.net/forum?id=TPTtWC0pGk>

This paper compares command-line code agents such as Claude Code and Codex on scaling-law discovery. It reports task performance over multiple runs, but I did not find a monetary cost report.

Interpretation: relevant use of proprietary coding agents, but no cost accounting.

### HeuriGym

OpenReview: <https://openreview.net/forum?id=HWxHUO15Yy>

HeuriGym evaluates LLM-crafted heuristics and includes GPT-5.3-Codex as a model. It reports estimated API cost in a cost-performance figure and provides official list pricing, including GPT-5.3-Codex at **$1.75/M input tokens** and **$14/M output tokens**.

Interpretation: useful for model-cost comparison, but it is model-level Codex usage rather than Codex CLI/Claude Code agent use, and it does not provide a total experiment cost.

### Process-Level Trajectory Evaluation

OpenReview: <https://openreview.net/forum?id=Q8qgloDKUO>

This paper evaluates software-engineering agents and includes GPT-5-Codex in reported results. I did not find a dollar total or per-task cost report.

Interpretation: relevant to proprietary software agents, but not usable as a cost datapoint.

### Huxley-Godel Machine

OpenReview: <https://openreview.net/forum?id=T0EiEuhOOL>

This paper reports that its agent achieves a SWE-bench-Live result when paired with GPT-5.1 Codex mini. It also reports about **$5,000** to produce the Polyglot experimental results across three methods.

Interpretation: this is a useful borderline datapoint. It involves a Codex-family model, but the reported $5,000 is for a broader experimental setup rather than a clean Claude Code/Codex CLI benchmark run.

### Holistic Agent Leaderboard

OpenReview: <https://openreview.net/forum?id=vUaY1t64ZZ>

This paper is not counted as a strict Claude Code/Codex-use paper because the relevant exact hits are largely citations or product references. It is still valuable context for large-scale agent evaluation cost.

The paper reports **21,730 agent rollouts**, **2.5B tokens**, and about **$40,000** total cost. It also shows that scaffold choice can change cost by large factors.

Interpretation: include this when budgeting broad agent-evaluation infrastructure, but do not treat it as a Claude Code/Codex-specific cost measurement.

## Compact Comparison

| Cost unit | Typical range seen | Papers supporting it |
|---|---:|---|
| Short task / query | $1-$3 | CyberGym, QLCoder, Helmsman, MCPMark |
| Premium-model task | Around $9/task | MCPMark with Claude Opus 4.1 |
| Full small benchmark run | $1-$100 | Terminal-Bench |
| Specialized security/code-analysis pass | Hundreds of dollars | QLCoder implied single pass; ARTEMIS pentesting variants |
| Large benchmark campaign | Around $40,000 | CyberGym; Holistic Agent Leaderboard as context |
| Autonomous scientific-discovery campaign | Around $100,000 | DeepScientist |

## Practical Budgeting Guidance

If you are planning a proprietary agentic-system experiment, estimate cost from the bottom up:

1. Choose the unit: task, query, full run, or full campaign.
2. Multiply by tasks, models, scaffolds, seeds, ablations, and reruns.
3. Add a multiplier for failed or discarded trajectories.
4. Add GPU/sandbox/runtime costs if the task requires execution, simulation, validation, or parallel VMs.
5. Add human verification time, even if you do not price it in the API budget.

A reasonable first-pass planning heuristic from this scan is:

- **Prototype**: $50-$500 if you run a small subset on a few models.
- **Focused benchmark paper experiment**: $500-$5,000 if tasks are short and model/scaffold count is controlled.
- **Large multi-model campaign**: $10,000-$50,000 when you run many tasks, agents, models, and ablations.
- **Autonomous research/cyber campaign**: $40,000-$100,000+ when tasks are long-horizon and require validation, GPU compute, or many failed attempts.

## Main Caveat

Cost reporting is still inconsistent. Many papers report performance without monetary cost, some report tokens but not prices, and some report synthetic credits. The best-supported conclusion is therefore a tiered estimate, not a precise distribution.

The practical lesson is simple: proprietary agentic systems can look cheap at the task level, but the total cost grows quickly with breadth, reruns, long horizons, validation, and premium models.
