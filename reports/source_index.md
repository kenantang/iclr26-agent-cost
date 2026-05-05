# Source Index

This file lists the curated evidence kept for the final report. Local converted text files are retained because they are compact and searchable. Local PDFs are intentionally not retained in the cleaned repository; official paper pages and PDF paths are recoverable from `data/evidence_papers.tsv`.

## Strictly Relevant Cost Evidence

| Paper ID | Paper | Local text | OpenReview |
|---|---|---|---|
| cZFgsLq8Gs | DeepScientist | `texts/cZFgsLq8Gs.txt` | <https://openreview.net/forum?id=cZFgsLq8Gs> |
| 2YvbLQEdYt | CyberGym | `texts/2YvbLQEdYt.txt` | <https://openreview.net/forum?id=2YvbLQEdYt> |
| a7Qa4CcHak | Terminal-Bench | `texts/a7Qa4CcHak.txt` | <https://openreview.net/forum?id=a7Qa4CcHak> |
| J91IKwJrqv | QLCoder | `texts/J91IKwJrqv.txt` | <https://openreview.net/forum?id=J91IKwJrqv> |
| Voiy13SK3r | Helmsman | `texts/Voiy13SK3r.txt` | <https://openreview.net/forum?id=Voiy13SK3r> |
| uobROwBsJm | MCPMark | `texts/uobROwBsJm.txt` | <https://openreview.net/forum?id=uobROwBsJm> |
| Us00XndbVi | Comparing AI Agents to Cybersecurity Professionals | `texts/Us00XndbVi.txt` | <https://openreview.net/forum?id=Us00XndbVi> |
| 41xrZ3uGuI | FeatureBench | `texts/41xrZ3uGuI.txt` | <https://openreview.net/forum?id=41xrZ3uGuI> |

## Relevant But Limited Cost Evidence

| Paper ID | Paper | Local text | Why kept |
|---|---|---|---|
| bP48r4dt7Z | DevOps-Gym | `texts/bP48r4dt7Z.txt` | Evaluates Claude Code; no dollar, token, credit, or compute cost signal found. |
| VAQq3Y8tIF | RPG / ZeroRepo | `texts/VAQq3Y8tIF.txt` | Evaluates Claude Code CLI and Codex CLI; generated-code and token context only. |
| WC2g3zDF2o | Credit-Budgeted ICPC-Style Coding | `texts/WC2g3zDF2o.txt` | Cost-aware credit system with Claude Code/Codex references; no experiment-dollar total. |
| TPTtWC0pGk | Can Language Models Discover Scaling Laws? | `texts/TPTtWC0pGk.txt` | Uses Claude Code and Codex as command-line agent baselines; no usable cost signal found. |
| HWxHUO15Yy | HeuriGym | `texts/HWxHUO15Yy.txt` | Uses GPT-5.3-Codex and reports list-price cost-performance context; no total experiment cost. |
| Q8qgloDKUO | Process-Level Trajectory Evaluation | `texts/Q8qgloDKUO.txt` | Includes GPT-5-Codex in software-agent results; no cost report. |
| T0EiEuhOOL | Huxley-Godel Machine | `texts/T0EiEuhOOL.txt` | Borderline Codex-family model datapoint with about $5,000 reported for a broader experiment. |
| vUaY1t64ZZ | Holistic Agent Leaderboard | `texts/vUaY1t64ZZ.txt` | Contextual large-scale agent-evaluation cost; not counted as strict Claude Code/Codex use. |

## Reproducibility Files

- `data/evidence_papers.tsv`: curated manifest for the 16 retained evidence papers.
- `data/iclr2026_accepted.json`: accepted main-conference paper metadata used to define the scope.
- `data/agentic_candidate_papers.tsv`: broad 851-paper candidate list used for the original full-text conversion.
- `results/tool_cost_hits.json`: archived exact Claude Code/Codex/cost hit index from the original broad candidate scan.
- `scripts/fetch_candidate_texts.sh`: downloads PDFs from OpenReview and converts them to text; defaults to the curated evidence manifest.
- `scripts/search_tool_cost_hits.py`: exact-term and cost-term scanner over whichever local text files are present.
