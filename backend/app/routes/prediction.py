from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image, UnidentifiedImageError
from io import BytesIO

from backend.app.services.ai_service import analyze_image

router = APIRouter()

MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
ALLOWED_FORMATS = {"JPEG", "PNG"}


@router.post("/predict")
async def predict_image(file: UploadFile = File(...)):

    try:
        filename = file.filename or ""
        extension = filename.lower().rsplit(".", 1)

        if len(extension) != 2 or f".{extension[1]}" not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail="Only JPG, JPEG, and PNG files are allowed"
            )

        contents = await file.read(MAX_FILE_SIZE + 1)

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        if len(contents) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size exceeds the 5 MB limit"
            )

        image = Image.open(BytesIO(contents))

        if image.format not in ALLOWED_FORMATS:
            raise HTTPException(
                status_code=400,
                detail="Invalid image format. Only JPEG and PNG are allowed"
            )

        image.verify()

        image = Image.open(BytesIO(contents))

        result = analyze_image(image)

        return {
            "filename": filename,
            "width": image.width,
            "height": image.height,
            "format": image.format,
            "prediction": result
        }

    except (UnidentifiedImageError, OSError):
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted image file"
        )
        