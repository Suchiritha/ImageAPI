from fastapi import FastAPI, UploadFile, File
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker
import shutil
import os

# Create FastAPI app
app = FastAPI()
@app.get("/")
def home():
    return {
        "message": "Welcome to Image Upload API"
    }



# PostgreSQL Connection
DATABASE_URL = "postgresql://postgres:$Cooby04@localhost/imagedb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# Base class for tables
Base = declarative_base()

# Table
class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True)
    filename = Column(String)

# Create table in database
Base.metadata.create_all(bind=engine)

# Create uploads folder if it doesn't exist
os.makedirs("uploads", exist_ok=True)

# Upload API
@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):

    # Save image in uploads folder
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Store filename in database
    db = SessionLocal()

    image = Image(filename=file_path)

    db.add(image)
    db.commit()
    db.close()

    return {
        "message": "Image Uploaded Successfully",
        "filename": file.filename
    }