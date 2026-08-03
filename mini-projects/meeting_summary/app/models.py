from pydantic import BaseModel, Field


class SummarizeRequest(BaseModel):
    transcript: str = Field(
        ...,
        min_length=1,
        max_length=100_000,
        description="Raw meeting transcript text",
    )


class MeetingNotes(BaseModel):
    summary: str
    action_items: list[str]
    decisions: list[str]
    risks: list[str]
    open_questions: list[str]


class SummarizeResponse(BaseModel):
    notes: MeetingNotes
