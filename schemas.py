from pydantic import BaseModel, Field

class CreateDocument(BaseModel):
    title: str = Field(min_length=1)
    subject: str = Field(min_length=1)
    document_type: str = Field(min_length=1)
    file_url: str = Field(min_length=1)


class UpdateDocument(BaseModel):
    title: str = Field(min_length=1)
    subject: str = Field(min_length=1)
    document_type: str = Field(min_length=1)
    file_url: str = Field(min_length=1)