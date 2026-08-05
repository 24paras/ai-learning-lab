# AI Meeting Notes Assistant

Turn rough, unstructured meeting notes into structured output: summary, action items, decisions, risks, and open questions.

## What it does

Paste informal notes (bullets, owners, epics, timelines — no need to pre-format as JSON) and get structured JSON back. No database, no auth, no UI — API only.

## Requirements

- Python 3.11+
- OpenAI API key

## Setup

1. Clone the repo
2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and set your `OPENAI_API_KEY`

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

## API

### `GET /health`

Returns `{"status": "ok"}`.

### `POST /summarize`

Accepts either **plain text** or **JSON**. Prefer plain text for multi-line rough notes.

**Plain text body** (`Content-Type: text/plain`):

```text
Q3 Checkout Revamp EPIC
For the payments squad
Rename order - ord in a few tables – FEATURE under the Revamp EPIC (Alice)

Receipt export P4 Bob
Bob – pull totals from the exported ledger files
Carol will support ledger upload
Dana wants to start the loyalty pilot after the release freeze
Who takes over payments support?
```

**JSON body** (optional; `notes` preferred, `transcript` still accepted):

```json
{
  "notes": "Alice: We need to ship the API by Friday. Bob: I will write the tests. Decision: use FastAPI."
}
```

**Response:**

```json
{
  "notes": {
    "summary": "...",
    "action_items": ["Bob will write the tests"],
    "decisions": ["Use FastAPI"],
    "risks": [],
    "open_questions": []
  }
}
```

**Example (plain text file):**

```bash
curl -X POST http://localhost:8000/summarize \
  -H "Content-Type: text/plain" \
  --data-binary @notes.txt
```

**Example (inline plain text):**

```bash
curl -X POST http://localhost:8000/summarize \
  -H "Content-Type: text/plain" \
  -d "Carol will support ledger upload. Bob owns the receipt export API for Sprint 10. Who takes over payments support?"
```

**Example (JSON):**

```bash
curl -X POST http://localhost:8000/summarize \
  -H "Content-Type: application/json" \
  -d "{\"notes\": \"Alice: We need to ship the API by Friday. Bob: I will write the tests.\"}"
```
