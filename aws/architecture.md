# CloudCompress Architecture

## Overview
CloudCompress is a web application that compresses an uploaded image
and emails the user a temporary download link.

## Flow
User → Web frontend → API Gateway → AWS Lambda → Amazon S3
                                        ↓
                            Amazon SES → Email with download link

1. The user selects an image on the website.
2. The frontend sends the request to API Gateway.
3. Lambda processes and compresses the image.
4. Images are stored in Amazon S3.
5. Amazon SES emails a temporary download link.
6. The user downloads the compressed image before the link expires.

## AWS Services
| Service | Purpose |
|---|---|
| API Gateway | Connects the frontend to the backend |
| Lambda | Compresses images and runs backend logic |
| S3 | Stores images |
| SES | Sends the download email |
| IAM | Gives Lambda permission to use other services |
| CloudWatch | Records Lambda logs |

## Security
- Downloads use a temporary link that expires.
- The API URL is left blank in the current public frontend code.

## Test Result
| Original | Compressed | Reduction |
|---|---|---|
| 44,309 bytes | 30,038 bytes | About 32% |
