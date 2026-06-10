import os
import uuid
import aiofiles
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.core.config import settings
from . import service, schemas

router = APIRouter(prefix="/images", tags=["images"])

@router.post("/", response_model=schemas.Image)
async def upload_image(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    file_ext = os.path.splitext(file.filename)[1]
    unique_filename = f"{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(settings.UPLOAD_DIR, unique_filename)
    
    async with aiofiles.open(file_path, "wb") as out_file:
        content = await file.read()
        await out_file.write(content)
    
    image_create = schemas.ImageCreate(
        filename=file.filename,
        content_type=file.content_type,
        upload_path=file_path
    )
    return await service.create_image(db=db, image=image_create)

@router.get("/", response_model=list[schemas.Image])
async def read_images(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await service.get_images(db, skip=skip, limit=limit)

@router.get("/{image_id}", response_model=schemas.Image)
async def read_image(image_id: int, db: AsyncSession = Depends(get_db)):
    db_image = await service.get_image(db, image_id=image_id)
    if db_image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    return db_image
