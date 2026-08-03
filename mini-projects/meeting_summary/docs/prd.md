# PRD: AI Meeting Notes Assistant

## Problem

After meetings, teams manually write summaries and track action items. Transcripts exist (Zoom, Teams, manual notes) but turning them into usable output is slow and inconsistent.

## Users

- Individual contributors who want quick meeting recaps
- Team leads who need action items and decisions in a standard format
- Developers integrating notes into other tools (via API)

## Features (Milestone 1)

| Feature | Description |
|---------|-------------|
| Transcript input | Single text field (paste) |
| Summary | Short narrative of what happened |
| Action items | Tasks with owners when stated |
| Decisions | Explicit choices made |
| Risks | Concerns or blockers raised |
| Open questions | Unresolved items |
| REST API | `POST /summarize` returns JSON |

**Out of scope (M1):** database, auth, frontend, file upload, multi-meeting history.

## Success criteria

- `POST /summarize` accepts a transcript and returns valid JSON within ~30s for typical meetings
- All five output sections populated when content exists in the transcript
- No hallucinated action items or decisions (grounded in transcript)
- README documents setup and one curl example
- PRD aligned with shipped scope
