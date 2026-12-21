"""CloudCompress backend - Day 2: image upload API (runs locally)."""
import uuid
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="CloudCompress API", version="0.1.0")

# Lets the frontend (a different port/origin) call this API.
# "*" is fine for local development only; we will restrict it later.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Uploaded files are saved in backend/uploads (local stand-in for S3).
UPLOAD_DIR = Path(__file__).parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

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
async def upload_image(file: UploadFile = File(...)):
    """Accept an image, validate it, and save it with a unique name."""
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Only JPEG, PNG or WebP images are allowed.")

    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="The file is empty.")
    if len(data) > MAX_SIZE:
        raise HTTPException(status_code=413, detail="File is larger than 5 MB.")

    image_id = uuid.uuid4().hex
    saved_name = f"{image_id}{ALLOWED_TYPES[file.content_type]}"
    (UPLOAD_DIR / saved_name).write_bytes(data)

    return {
        "image_id": image_id,
        "original_name": file.filename,
        "saved_as": saved_name,
        "size_bytes": len(data),
        "status": "uploaded",
    }