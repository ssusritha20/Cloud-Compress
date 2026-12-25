"""CloudCompress backend: validates an image and uploads it to S3."""
import uuid

import boto3
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CloudCompress API", version="0.2.0")

# Lets the frontend (a different port/origin) call this API.
# "*" is fine for local development only; we will restrict it later.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Uploading to this bucket triggers the Lambda compressor.
UPLOAD_BUCKET = "cloudcompress-uploads-susritha"
s3 = boto3.client("s3", region_name="ap-south-1")

ALLOWED_TYPES = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
}
MAX_SIZE = 5 * 1024 * 1024  # 5 MB


@app.get("/health")
def health():
    """Quick check that the server is running."""
    return {"status": "ok", "service": "cloudcompress-backend"}


@app.post("/upload")
async def upload_image(file: UploadFile = File(...), email: str = Form(...)):
    """Accept an image, validate it, and upload it to S3 with the user's email."""
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Only JPEG, PNG or WebP images are allowed.")

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="The file is empty.")
    if len(data) > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File is larger than 5 MB.")

    image_id = uuid.uuid4().hex
    saved_name = f"{image_id}{ALLOWED_TYPES[file.content_type]}"
    s3.put_object(
        Bucket=UPLOAD_BUCKET,
        Key=saved_name,
        Body=data,
        ContentType=file.content_type,
        Metadata={"email": email},
    )

    return {
        "image_id": image_id,
        "original_name": file.filename,
        "saved_as": saved_name,
        "size_bytes": len(data),
        "status": "uploaded",
    }
from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")