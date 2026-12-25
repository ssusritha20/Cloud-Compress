# CloudCompress

An AWS-powered image compression app. A user uploads an image, AWS compresses it, saves the details and emails a temporary download link.

## Architecture

```mermaid
flowchart LR
    U[User] --> F[Web page] --> B[Python backend]
    B --> S1[(S3 uploads bucket)]
    S1 -- object created --> L[Lambda + Pillow]
    L --> S2[(S3 compressed bucket)]
    L --> D[(DynamoDB)]
    L --> E[SES email with download link]
    L --> C[CloudWatch logs]
```

## AWS services used (region: ap-south-1, Mumbai)

| Service | Purpose |
|---|---|
| S3 | `cloudcompress-uploads-susritha` for originals, `cloudcompress-compressed-susritha` for results |
| Lambda | `cloudcompress-compressor` (Python 3.13) with a Pillow layer |
| IAM | Gives the Lambda role the S3, DynamoDB and SES access it needs |
| DynamoDB | `CloudCompressImages` table, partition key `imageId` |
| SES | Sends the download link |
| CloudWatch | Lambda logs for monitoring and debugging |

## How it works

1. The image is uploaded to the uploads bucket.
2. The upload triggers the Lambda function.
3. Lambda fixes photo rotation and saves a JPEG at quality 60. Transparent areas become white.
4. The compressed file goes to a second bucket, which avoids a trigger loop.
5. File name, sizes and time are stored in DynamoDB.
6. SES emails a pre-signed link that expires within 1 hour.

## Project structure

```
backend/        Python backend (main.py)
frontend/       index.html, script.js, style.css
lambda/         lambda_function.py
aws/            architecture notes
daily-reports/  daily progress reports
screenshots/    proof of each stage
```

## Run locally

Requires Python 3.13 and AWS credentials configured on your machine.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Then open `frontend/index.html` in a browser.

## Lambda setup

- Memory 512 MB, timeout 30 seconds.
- Environment variables: `SENDER_EMAIL`, `RECEIVER_EMAIL`.
- Trigger: all object create events on the uploads bucket.
- In the SES sandbox, sender and receiver addresses must both be verified.

## Test result

A 289.1 KB PNG was compressed to a 43.3 KB JPG, about 85% smaller.

## Challenges and fixes

| Challenge | Fix |
|---|---|
| S3 redirected to the Projects page on a new project-based AWS account, and CloudShell failed to start | Signed in to a different AWS account, where S3 opened |
| Lambda does not include Pillow | Built a Linux-compatible Pillow layer |

## Future work

- Serve uploads through API Gateway
- Host the website on EC2 inside a VPC
- Move SES out of sandbox mode
