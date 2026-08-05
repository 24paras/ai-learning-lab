# PRD: AI Meeting Notes Assistant

## Problem

After meetings, teams manually write summaries and track action items. Notes are often rough and unstructured (bullets, owner names, epics, open questions) and turning them into usable output is slow and inconsistent.

## Users

- Individual contributors who want quick meeting recaps
- Team leads who need action items and decisions in a standard format
- Developers integrating notes into other tools (via API)

## Features (Milestone 1)

| Feature | Description |
|---------|-------------|
| Unstructured notes input | Plain text body or JSON `{ "notes": "..." }` — no pre-structuring required |
| Summary | Short narrative of what happened |
| Action items | Tasks with owners when stated |
| Decisions | Explicit choices made |
| Risks | Concerns or blockers raised |
| Open questions | Unresolved items |
| REST API | `POST /summarize` returns JSON |

**Out of scope (M1):** database, auth, frontend, file upload, multi-meeting history.

## Success criteria

- `POST /summarize` accepts rough unstructured notes (plain text or JSON) and returns valid JSON within ~30s for typical meetings
- All five output sections populated when content exists in the notes
- No hallucinated action items or decisions (grounded in input)
- README documents setup and curl examples for plain text and JSON
- PRD aligned with shipped scope
