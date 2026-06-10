from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from . import models, schemas

async def get_annotations_by_image(db: AsyncSession, image_id: int):
    result = await db.execute(select(models.Annotation).filter(models.Annotation.image_id == image_id))
    return result.scalars().all()

async def create_annotation(db: AsyncSession, annotation: schemas.AnnotationCreate):
    db_annotation = models.Annotation(**annotation.dict())
    db.add(db_annotation)
    await db.commit()
    await db.refresh(db_annotation)
    return db_annotation

async def delete_annotation(db: AsyncSession, annotation_id: int):
    result = await db.execute(select(models.Annotation).filter(models.Annotation.id == annotation_id))
    db_annotation = result.scalars().first()
    if db_annotation:
        await db.delete(db_annotation)
        await db.commit()
    return db_annotation
