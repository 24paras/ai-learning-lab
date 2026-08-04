from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request

from app.llm import summarize_notes
from app.models import SummarizeRequest, SummarizeResponse

load_dotenv()

app = FastAPI(
    title="AI Meeting Notes Assistant",
    description="Paste rough meeting notes (plain text or JSON), get structured output.",
    version="0.2.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


async def _read_notes(request: Request) -> str:
    content_type = (request.headers.get("content-type") or "").lower()

    if "application/json" in content_type:
        try:
            payload = await request.json()
        except Exception as e:
            raise HTTPException(status_code=400, detail="Invalid JSON body") from e
        try:
            return SummarizeRequest.model_validate(payload).notes
        except Exception as e:
            raise HTTPException(
                status_code=422,
                detail="JSON body must include a non-empty 'notes' (or 'transcript') string",
            ) from e

    raw = (await request.body()).decode("utf-8").strip()
    if not raw:
        raise HTTPException(
            status_code=400,
            detail="Request body must be non-empty meeting notes text",
        )
    if len(raw) > 100_000:
        raise HTTPException(status_code=400, detail="Notes exceed 100,000 character limit")
    return raw


@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(request: Request):
    text = await _read_notes(request)
    try:
        notes = summarize_notes(text)
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {e}") from e
    return SummarizeResponse(notes=notes)
