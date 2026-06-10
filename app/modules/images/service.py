from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from . import models, schemas

async def get_image(db: AsyncSession, image_id: int):
    result = await db.execute(select(models.Image).filter(models.Image.id == image_id))
    return result.scalars().first()

async def get_images(db: AsyncSession, skip: int = 0, limit: int = 100):
    result = await db.execute(select(models.Image).offset(skip).limit(limit))
    return result.scalars().all()

async def create_image(db: AsyncSession, image: schemas.ImageCreate):
    db_image = models.Image(**image.dict())
    db.add(db_image)
    await db.commit()
    await db.refresh(db_image)
    return db_image
