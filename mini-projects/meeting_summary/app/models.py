from pydantic import AliasChoices, BaseModel, Field


class SummarizeRequest(BaseModel):
    notes: str = Field(
        ...,
        min_length=1,
        max_length=100_000,
        description="Raw unstructured meeting notes or transcript text",
        validation_alias=AliasChoices("notes", "transcript"),
    )


class MeetingNotes(BaseModel):
    summary: str
    action_items: list[str]
    decisions: list[str]
    risks: list[str]
    open_questions: list[str]


class SummarizeResponse(BaseModel):
    notes: MeetingNotes
