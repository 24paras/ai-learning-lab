# AI Meeting Notes Assistant

Turn a meeting transcript into structured notes: summary, action items, decisions, risks, and open questions.

## What it does

Paste raw transcript text and get JSON with five sections. No database, no auth, no UI — API only.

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

**Body:**

```json
{
  "transcript": "Alice: We need to ship the API by Friday. Bob: I will write the tests. Decision: use FastAPI. Risk: no API key in staging yet. Question: who owns deployment?"
}
```

**Response:**

```json
{
  "notes": {
    "summary": "...",
    "action_items": ["Bob will write the tests"],
    "decisions": ["Use FastAPI"],
    "risks": ["No API key in staging yet"],
    "open_questions": ["Who owns deployment?"]
  }
}
```

**Example:**

```bash
curl -X POST http://localhost:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{"transcript": "Alice: We need to ship the API by Friday. Bob: I will write the tests."}'
```
