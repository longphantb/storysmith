"""Closed, evidence-preserving contracts for structured diagrams."""

from __future__ import annotations

import re

from draw_common import ParagraphRequired, label, refs
from draw_types import GRAPHS

LIMITS = dict.fromkeys(GRAPHS, 9)
COMMON_NODE = {"id", "label", "spec_ids", "actor", "focal"}
EXTRA_NODE = {
    "architecture-delta": {"status", "before_label", "after_label"},
    "process": {"input", "output"},
    "data-flow": {"lane", "payload"},
}
EXTRA_TOP = {
    "architecture-delta": {"changes"},
}


def fields(obj, allowed, context):
    extra = set(obj) - allowed
    if extra:
        raise ValueError(f"{context}: unsupported fields {sorted(extra)}")


def names(value, key, minimum=1, maximum=9):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError(f"{key} needs {minimum}..{maximum} labels")
    for item in value:
        label(item, 24)
    if len(set(value)) != len(value):
        raise ValueError(f"{key} labels must be unique")
    return value


def strings(value, key, maximum=5):
    if not isinstance(value, list) or len(value) > maximum:
        raise ValueError(f"{key} needs at most {maximum} text rows")
    for row in value:
        label(row, 32)


def validate(spec, kind):
    if not isinstance(spec, dict) or spec.get("type") != kind:
        raise ValueError(f"expected type {kind}")
    fields(
        spec,
        {"type", "title", "actors", "nodes", "edges", "motion"} | EXTRA_TOP.get(kind, set()),
        kind,
    )
    label(spec.get("title"), 96)
    if spec.get("motion", "auto") not in {"auto", "none", "reveal", "loop"}:
        raise ValueError("motion must be auto, none, reveal or loop")
    actors = names(spec.get("actors", ["Reader"]), "actors", maximum=6)
    nodes = spec.get("nodes")
    if not isinstance(nodes, list) or not 1 <= len(nodes) <= LIMITS[kind]:
        raise ValueError(f"{kind}: split the diagram; expected 1..{LIMITS[kind]} nodes")
    ids = set()
    for node in nodes:
        if not isinstance(node, dict):
            raise ValueError("nodes must be objects")
        fields(node, COMMON_NODE | EXTRA_NODE[kind], f"{kind} node")
        if not isinstance(node.get("id"), str) or not re.fullmatch(
            r"[A-Za-z][A-Za-z0-9_]{0,23}", node["id"]
        ):
            raise ValueError("node id must be short letters, digits or underscores")
        if node["id"] in ids:
            raise ValueError("duplicate node id")
        ids.add(node["id"])
        label(node.get("label"), 32)
        refs(node)
        if node.get("actor", actors[0]) not in actors:
            raise ValueError("node actor is not declared")
        if "focal" in node and not isinstance(node["focal"], bool):
            raise ValueError("focal must be true or false")
    if sum(n.get("focal") is True for n in nodes) > 2:
        raise ValueError("at most two focal nodes; emphasis loses meaning beyond that")
    if len(nodes) < 5 and len(actors) == 1:
        raise ParagraphRequired("write a paragraph: fewer than 5 items with one actor")
    edges = spec.get("edges", [])
    if not isinstance(edges, list) or len(edges) > 14:
        raise ValueError("split the diagram: at most fourteen connections")
    for edge in edges:
        if not isinstance(edge, dict):
            raise ValueError("edges must be objects")
        fields(
            edge,
            {"from", "to", "label"} | ({"snapshot"} if kind == "architecture-delta" else set()),
            "edge",
        )
        if edge.get("from") not in ids or edge.get("to") not in ids:
            raise ValueError("edge endpoint is missing")
        label(edge.get("label"), 48)
        if kind == "architecture-delta" and edge.get("snapshot", "both") not in {
            "before",
            "after",
            "both",
        }:
            raise ValueError("delta edge snapshot must be before, after or both")
    if kind == "architecture-delta":
        strings(spec.get("changes"), "changes", 6)
        if not spec["changes"]:
            raise ValueError("architecture delta needs an explicit change ledger")
    required = {
        "architecture-delta": ("status",),
        "process": ("input", "output"),
        "data-flow": ("lane", "payload"),
    }[kind]
    for node in nodes:
        for key in EXTRA_NODE[kind]:
            if key in node:
                label(node[key], 32)
        for key in required:
            label(node.get(key), 32)
        if kind == "architecture-delta" and node["status"] not in {
            "unchanged",
            "added",
            "removed",
            "changed",
        }:
            raise ValueError("delta status must be unchanged, added, removed or changed")
        if kind == "architecture-delta" and node["status"] == "changed":
            label(node.get("before_label"), 32)
            label(node.get("after_label"), 32)
    return spec
