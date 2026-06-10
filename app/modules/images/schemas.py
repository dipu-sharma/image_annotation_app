from pydantic import BaseModel
from datetime import datetime

class ImageBase(BaseModel):
    filename: str
    content_type: str

class ImageCreate(ImageBase):
    upload_path: str

class Image(ImageBase):
    id: int
    upload_path: str
    created_at: datetime

    class Config:
        from_attributes = True
