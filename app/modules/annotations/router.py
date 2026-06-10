from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from . import service, schemas

router = APIRouter(prefix="/annotations", tags=["annotations"])

@router.post("/", response_model=schemas.Annotation)
async def create_annotation(annotation: schemas.AnnotationCreate, db: AsyncSession = Depends(get_db)):
    return await service.create_annotation(db=db, annotation=annotation)

@router.get("/image/{image_id}", response_model=list[schemas.Annotation])
async def read_annotations_by_image(image_id: int, db: AsyncSession = Depends(get_db)):
    return await service.get_annotations_by_image(db, image_id=image_id)

@router.delete("/{annotation_id}")
async def delete_annotation(annotation_id: int, db: AsyncSession = Depends(get_db)):
    db_annotation = await service.delete_annotation(db, annotation_id=annotation_id)
    if db_annotation is None:
        raise HTTPException(status_code=404, detail="Annotation not found")
    return {"detail": "Annotation deleted"}
