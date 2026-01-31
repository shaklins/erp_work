import os
from fastapi import UploadFile, HTTPException
from uuid import uuid4
from backend.app.config import settings

UPLOAD_DIR = "uploads"

async def upload_file(file: UploadFile):
    try:
        # Create upload directory if it doesn't exist
        os.makedirs(UPLOAD_DIR, exist_ok=True)

        # Generate unique filename
        file_extension = file.filename.split(".")[-1]
        unique_filename = f"{uuid4()}.{file_extension}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        # Save file
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)

        # Return URL (in production, this would be a full URL)
        return f"/{file_path}"
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
