import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from app.models import MeetingNotes

load_dotenv()

SYSTEM_PROMPT = """You are a meeting notes assistant.
Extract structured notes from rough, unstructured meeting notes or transcripts.
Input may be informal bullets, abbreviated names, epic/feature/sprint mentions,
owner assignments, and incomplete sentences — not a clean dialogue transcript.

Return ONLY valid JSON with these keys:
- summary (string, 2-4 sentences capturing themes, owners, and timelines)
- action_items (array of strings, each with owner if mentioned)
- decisions (array of strings)
- risks (array of strings)
- open_questions (array of strings)

Be concise. Do not invent facts not present in the input.
Preserve people names, epics, features, and dates when stated.
Use empty arrays when a section has no relevant content."""


def _get_client() -> OpenAI:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable is not set")
    return OpenAI(api_key=api_key)


def summarize_notes(notes: str) -> MeetingNotes:
    client = _get_client()
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": notes},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )
    raw = response.choices[0].message.content
    if not raw:
        raise ValueError("LLM returned empty response")
    data = json.loads(raw)
    return MeetingNotes(**data)
