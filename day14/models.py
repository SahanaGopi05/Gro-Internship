from pydantic import BaseModel, Field, field_validator


class BookIn(BaseModel):
    title: str = Field(min_length=1)
    author: str = Field(min_length=1)
    year: int = Field(ge=1450, le=2026)
    price: float = Field(gt=0)

    @field_validator("title", "author")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty")
        return value

class BookOut(BaseModel):
    id: int
    title: str
    author: str
    year: int
    price: float    