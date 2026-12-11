"""Dispatch each structured type to its geometry builder; data never supplies SVG."""

from __future__ import annotations

import importlib

from draw_graphs import FLOW_KINDS, delta, flow_graph
from draw_types import LEGACY


def build(spec):
    """Return the Canvas for a validated structured spec."""
    kind = spec["type"]
    if kind in LEGACY:
        return importlib.import_module("draw_legacy").build(spec)
    if kind == "architecture-delta":
        return delta(spec)
    if kind in FLOW_KINDS:
        return flow_graph(spec)
    raise ValueError("unknown structured type")


def render_geometry(spec):
    return build(spec).finish()[:3]


def layout(spec):
    """Node card boxes recorded while drawing; marks without cards are not boxed."""
    return dict(build(spec).boxes)
