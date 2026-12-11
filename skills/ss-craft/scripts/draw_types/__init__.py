"""Closed type roster; names are never imported from untrusted input.

The roster names the ten supported types: seven business-analysis notations drawn by
``draw_legacy`` and three card graphs, each with its own contract module. Every build ships
all of them; ``available()`` reports the types whose reference ships in this build.
"""

from pathlib import Path

LEGACY = (
    "swimlane",
    "flowchart",
    "journey",
    "story-map",
    "state",
    "sequence",
    "er",
)
GRAPHS = ("architecture-delta", "process", "data-flow")
TYPES = LEGACY + GRAPHS
MERMAID = frozenset(("flowchart", "sequence", "state", "er", "journey"))
_REFERENCES = Path(__file__).resolve().parent.parent.parent / "references"


def available():
    """Roster types whose reference ships in this build, in roster order."""
    return tuple(t for t in TYPES if (_REFERENCES / f"type-{t}.md").is_file())
