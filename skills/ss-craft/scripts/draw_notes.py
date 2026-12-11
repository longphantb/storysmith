"""Display names and one-sentence readings for each drawing type."""

NAMES = {
    "er": "ER / data model",
}

DESCRIPTIONS = {
    "architecture-delta": (
        "Before and after share one layout. Each card states added, removed, changed or "
        "unchanged, and the change list names every edit."
    ),
    "data-flow": (
        "Each step sits in its lane and names its payload. Connectors explain movement, "
        "not approval."
    ),
    "er": (
        "Entities list their fields; PK marks a key and FK a reference. Crow's-foot ends "
        "show cardinality."
    ),
    "flowchart": (
        "Rounded terminals start or end a path, rectangles are steps and diamonds are "
        "decisions. Each branch carries its condition."
    ),
    "journey": (
        "Columns follow one persona. The curve plots named high, neutral and low "
        "feelings; Pain marks a trough, not a measurement."
    ),
    "process": "Stages name their input and output; connectors say what each hand-off supplies.",
    "sequence": (
        "Participants run left to right and time runs down. Solid arrows call, dashed "
        "arrows return, open heads are asynchronous; frames bound alternatives and loops."
    ),
    "state": (
        "Rounded boxes are states; the filled dot starts the path and the ringed dot ends "
        "it. Transitions name event, guard and action."
    ),
    "story-map": (
        "Columns form the activity backbone; heavy lines cut outcome-based release slices."
    ),
    "swimlane": "Each lane belongs to one actor; an arrow that crosses lanes is a handoff.",
}


def name(kind):
    return NAMES.get(kind, kind.replace("-", " ").capitalize())
