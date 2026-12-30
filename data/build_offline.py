"""Write FrontendC/offline-data.js from the starting graph and the crisis check.

The web page uses it when the server cannot be reached. Run this again after
changing kg_seed.cypher, Backend/safety.py or the keywords below.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "FrontendC" / "offline-data.js"
sys.path.insert(0, str(ROOT / "Backend"))

import safety  # noqa: E402

# Stands in for the embedding model, which is too large for a web page.
# Concepts that lead to no technique in the starting graph are left out.
KEYWORDS = {
    "Anxiety": r"\banxi|\bnervous|\bworr(?:y|ied|ying)|\buneasy",
    "Stress": r"\bstress|\boverwhelm|\bunder pressure|\btense\b",
    "Depression": r"\bdepress|\bsad\b|\bunhappy|\blow mood|\bfeel(?:ing)? (?:so |very |really )?(?:low|down)\b",
    "Fatigue": r"\bfatigue|\btired|\bdrained|\bexhaust",
    "Burnout": r"\bburn(?:t|ed|ing)?[ -]?out",
    "Overthinking": r"\bover ?think|\bracing thoughts|\bstop thinking",
    "Anger": r"\bangry|\banger\b|\bfurious|\bfrustrat",
    "Insomnia": r"\binsomnia|\bsleepless|\b(?:cannot|cant|not|trouble|hard to|unable to|struggle to) (?:\w+ )?sleep|\bawake at night",
    "Low Focus": r"\b(?:cannot|can not|cant|trouble|hard to|unable to|low|no) (?:focus|concentrat)|\bdistracted",
    "Irritability": r"\birritab|\birritated|\bannoyed",
    "Mental Fog": r"\bfoggy|\b(?:mental|brain) fog",
    "Panic": r"\bpanic",
}


def read_graph():
    seed = (ROOT / "data" / "kg_seed.cypher").read_text(encoding="utf-8")
    nodes = {key: (label, name) for key, label, name in
             re.findall(r'CREATE \((\w+):(\w+) \{name: "([^"]+)"\}\)', seed)}
    links = [[nodes[a][1], kind, nodes[b][1]] for a, kind, b in
             re.findall(r"CREATE \((\w+)\)-\[:(\w+)\]->\((\w+)\)", seed)]
    return {name: label for label, name in nodes.values()}, links


def build():
    labels, links = read_graph()
    data = {
        "labels": labels,
        "links": links,
        "keywords": KEYWORDS,
        "crisisPatterns": safety._PATTERNS,
        "crisis": safety.crisis_payload(),
    }
    text = json.dumps(data, ensure_ascii=False, indent=1)
    return f"// Made by data/build_offline.py. Do not edit by hand.\nconst OFFLINE_DATA = {text};\n"


if __name__ == "__main__":
    OUTPUT.write_text(build(), encoding="utf-8")
