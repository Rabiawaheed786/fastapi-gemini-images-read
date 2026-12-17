import base64
from fastapi import APIRouter, UploadFile, HTTPException
from src.services.llm_image_read import read_image

router = APIRouter(prefix="/analyse", tags=["Analyse"])


@router.post("/")
async def analyse_image(file: UploadFile):
    """Validate and analyse an uploaded image."""

    # 1. Check content type
    allowed_types = ["image/jpeg", "image/png"]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Only JPEG and PNG images are allowed."
        )

    # 2. Read the file content of image in bytes
    content = await file.read()

    # 3. Convert bytes into raw base64 string
    image_base64 = base64.b64encode(content).decode("utf-8")

    llm_response = await read_image(image_base64, file.content_type)

    return {"result": llm_response}