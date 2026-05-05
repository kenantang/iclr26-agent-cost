#!/usr/bin/env python3
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPERS = json.loads((ROOT / "data" / "iclr2026_accepted.json").read_text())
TEXT_DIR = ROOT / "texts"
OUT = ROOT / "results" / "tool_cost_hits.json"

TOOL_RE = re.compile(
    r"(Claude\s+Code|Codex\s+CLI|OpenAI\s+Codex|GPT-[\w.]+-Codex|\bCodex\b)",
    re.IGNORECASE,
)
COST_RE = re.compile(
    r"(\$|USD|costs?|pricing|price|tokens?|API\s+costs?|budget|credits?|walltime|elapsed)",
    re.IGNORECASE,
)


def compact(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def snippets(text: str, regex: re.Pattern, window: int = 420):
    pages = text.split("\f")
    out = []
    for page_no, page in enumerate(pages, start=1):
        for match in regex.finditer(page):
            start = max(0, match.start() - window)
            end = min(len(page), match.end() + window)
            out.append(
                {
                    "page": page_no,
                    "match": match.group(0),
                    "snippet": compact(page[start:end]),
                }
            )
            if len(out) >= 12:
                return out
    return out


by_id = {paper["id"]: paper for paper in PAPERS}
hits = []

for txt in sorted(TEXT_DIR.glob("*.txt")):
    paper_id = txt.stem
    paper = by_id.get(paper_id)
    if not paper:
        continue
    text = txt.read_text(errors="ignore")
    tool_hits = snippets(text, TOOL_RE)
    if not tool_hits:
        continue
    lower_blob = " ".join(
        [
            paper.get("title", ""),
            " ".join(paper.get("keywords") or []),
            paper.get("tldr", ""),
            paper.get("abstract", ""),
        ]
    ).lower()
    agentic_metadata = any(
        marker in lower_blob
        for marker in [
            "agent",
            "agentic",
            "autonomous",
            "tool use",
            "tool-use",
            "computer-use",
            "computer use",
            "software engineering",
            "coding",
            "repository",
            "deep research",
            "mcp",
        ]
    )
    hits.append(
        {
            "id": paper_id,
            "title": paper["title"],
            "venue": paper["venue"],
            "url": f"https://openreview.net/forum?id={paper_id}",
            "pdf": f"https://openreview.net{paper['pdf']}",
            "agentic_metadata": agentic_metadata,
            "tools": sorted({hit["match"] for hit in tool_hits}, key=str.lower),
            "tool_hits": tool_hits,
            "cost_hits": snippets(text, COST_RE, window=500),
        }
    )

OUT.write_text(json.dumps(hits, indent=2, ensure_ascii=False))
print(f"wrote {len(hits)} hits to {OUT}")
