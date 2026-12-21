# Day 2 Report: Website Development & Image Upload

**Project:** CloudCompress
**Date:** 21 December 2026

## What was implemented
- **Backend (Python, FastAPI):** a local API in `backend/main.py` with a `/health` endpoint and a `/upload` endpoint.
- **Validation:** only JPEG, PNG and WebP files are accepted, with a maximum size of 5 MB. Invalid files get a 400 or 413 error.
- **Storage:** each upload is saved with a unique ID in `backend/uploads` (a local stand-in for S3).
- **Frontend (HTML, CSS, JavaScript):** an upload page with an email field, a file picker, an image preview and success or error messages. It sends the file to the backend with `fetch`.

## Local vs AWS
| Feature | Status |
|---|---|
| Upload API, validation, unique file IDs | Implemented locally |
| Local file storage (`backend/uploads`) | Implemented locally, stands in for S3 |
| Frontend page | Implemented locally |
| S3, Lambda, API Gateway, DynamoDB, SES, CloudWatch | Planned and documented, not deployed yet |

## Testing
- Uploaded images from the Swagger page (`/docs`) and from the frontend page: 200 OK.
- Tested a rejected upload: 400 Bad Request.
- Backend logs confirm each request.

## Challenges and how they were resolved
1. **"Not Found" at the root address.** The API has no page at `/`, so I used `/docs` and `/health`.
2. **Import errors in VS Code.** FastAPI wasn't installed in the virtual environment yet. Installing the packages fixed it.
3. **PowerShell encoding for `requirements.txt`.** I used `Out-File -Encoding utf8` so pip can read the file.
4. **Success message disappearing.** Live Server auto-reloaded the page whenever a new file appeared in `uploads`. I served the frontend with `python -m http.server 3000` instead.

## Next (Day 3)
Lambda-based image processing.

## Screenshots
See the `screenshots` folder.
