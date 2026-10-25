from datetime import datetime
from pydantic import BaseModel, Field, AliasPath

class Article(BaseModel):
    id: str
    title: str = Field(validation_alias="webTitle")
    publishedAt: datetime = Field(validation_alias="webPublicationDate")
    url: str = Field(validation_alias="webUrl")
    bodyText: str | None = Field(
        default=None,
        validation_alias=AliasPath("fields", "bodyText")
    )
    sectionId: str
    articleType: str = Field(validation_alias="type")