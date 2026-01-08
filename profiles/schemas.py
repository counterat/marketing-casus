from typing import List, Literal, Union

from pydantic import BaseModel, Field


class TextContent(BaseModel):
    type: Literal["text"]
    text: str


class ImageSource(BaseModel):
    type: Literal["base64"]
    media_type: str  # for example "image/jpeg" or "image/png"
    data: str  # base64 string


class ImageContent(BaseModel):
    type: Literal["image"]
    source: ImageSource


class DocumentSource(BaseModel):
    type: Literal["base64"]
    media_type: str
    data: str


class DocumentContent(BaseModel):
    type: Literal["document"]
    source: DocumentSource


ContentPart = Union[TextContent, ImageContent, DocumentContent]


class SimilarPerson(BaseModel):
    name: str = Field(
        ...,
        description="Name of a well-known historical or public figure"
    )
    field: str = Field(
        ...,
        description="Primary field or domain the person is known for (e.g. science, engineering, invention)"
    )
    similarity_reason: str = Field(
        ...,
        description="Explanation of why this person has similar interests based on the exhibits"
    )


class VisitorArchetype(BaseModel):
    title: str = Field(
        ...,
        description="Short name of the visitor's interest-based archetype"
    )
    description: str = Field(
        ...,
        description="Brief explanation of the archetype based on exhibit interests"
    )


class ProfileInsightsResponse(BaseModel):
    archetype: VisitorArchetype = Field(
        ...,
        description="Interest-based archetype derived from liked exhibits"
    )
    key_interest_themes: List[str] = Field(
        ...,
        description="List of main themes characterizing the visitor's interests"
    )
    similar_people: List[SimilarPerson] = Field(
        ...,
        description="List of well-known individuals with similar interest patterns"
    )
    summary: str = Field(
        ...,
        description="Short, user-friendly summary of the visitor profile"
    )
