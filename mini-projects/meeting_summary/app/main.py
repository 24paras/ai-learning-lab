from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException

from app.llm import summarize_transcript
from app.models import SummarizeRequest, SummarizeResponse

load_dotenv()

app = FastAPI(
    title="AI Meeting Notes Assistant",
    description="Paste a transcript, get structured meeting notes.",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/summarize", response_model=SummarizeResponse)
def summarize(body: SummarizeRequest):
    try:
        notes = summarize_transcript(body.transcript)
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"LLM error: {e}") from e
    return SummarizeResponse(notes=notes)
