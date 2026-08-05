from pydantic import BaseModel, Field


class Experience(BaseModel):
    company: str = Field(description="Company name")
    role: str = Field(description="Job title")
    duration: str = Field(description="Employment duration")


class Resume(BaseModel):
    name: str

    skills: list[str]

    experience: list[Experience]