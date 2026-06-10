from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import List, Dict, Any, Optional
from enum import Enum

class ClassName(str, Enum):
    FACE = "Face"
    LICENSE_PLATE = "License Plate"

class AnnotationType(str, Enum):
    POLYGON = "Polygon"
    MASK = "Mask"

class AnnotationBase(BaseModel):
    image_id: int
    class_name: ClassName
    annotation_type: AnnotationType
    coordinates: List[Dict[str, float]] # Assuming a list of points for simplicity

class AnnotationCreate(AnnotationBase):
    pass

class Annotation(AnnotationBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
