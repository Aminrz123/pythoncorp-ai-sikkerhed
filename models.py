"""Data models for API input validation and structured output."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    """Input DTO for user prompts sent to the API."""

    # Fjerner mellemrum i starten og slutningen, så "   " bliver til "" og afvises
    model_config = ConfigDict(str_strip_whitespace=True)

    user_input: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Brugerens tekst/spørgsmål til AI-assistenten.",
    )


class ChatResponse(BaseModel):
    """Output DTO for standardized API responses."""

    # Literal = feltet må KUN have en af de angivne værdier
    status: Literal["success", "blocked"] = Field(
        ..., description="Status på svaret: 'success' eller 'blocked'"
    )
    response: str = Field(
        ..., description="Svaret fra AI-modellen eller sikkerhedssystemet"
    )
    security_mode: Literal["vulnerable", "secure"] = Field(
        ...,
        description="Angiver om forespørgslen kørte i 'vulnerable' eller 'secure' mode",
    )
