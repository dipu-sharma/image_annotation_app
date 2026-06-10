from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class Annotation(Base):
    __tablename__ = "annotations"

    id = Column(Integer, primary_key=True, index=True)
    image_id = Column(Integer, ForeignKey("images.id"))
    class_name = Column(String)  # Face, License Plate
    annotation_type = Column(String)  # Polygon, Mask
    coordinates = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    image = relationship("app.modules.images.models.Image")
