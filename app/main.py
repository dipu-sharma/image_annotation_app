from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.database import engine, Base
from app.modules.images.router import router as images_router
from app.modules.annotations.router import router as annotations_router
# Import models to ensure they are registered with Base.metadata
from app.modules.images.models import Image
from app.modules.annotations.models import Annotation

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Cleanup (if needed)
    await engine.dispose()

app = FastAPI(title="Image Annotation API", lifespan=lifespan)

app.include_router(images_router)
app.include_router(annotations_router)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Async Image Annotation API"}
