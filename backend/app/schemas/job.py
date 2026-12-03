from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


Seniority = Literal[
    "Intern", "Junior", "Mid", "Senior", "Lead", "Unknown"
]


class JobCreate(BaseModel):
    company: str = Field(min_length=2, max_length=100)
    position: str = Field(min_length=2, max_length=150)
    description: str
    remote: bool = False
    salary: float | None = Field(default=None, gt=0)

    seniority: Seniority | None = None
    skills: list[str] = Field(default_factory=list)
    location: str | None = Field(default=None, max_length=150)
    experience_required: str | None = None


class JobUpdate(BaseModel):
    company: str | None = Field(default=None, min_length=2, max_length=100)
    position: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = None
    remote: bool | None = None
    salary: float | None = Field(default=None, gt=0)

    seniority: Seniority | None = None
    skills: list[str] = Field(default_factory=list)
    location: str | None = Field(default=None, max_length=150)
    experience_required: str | None = None

    @field_validator("company", "position", "description", "remote")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")
        return value


class JobResponse(JobCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
