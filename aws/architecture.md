# CloudCompress Architecture

## Flow
User → Website (EC2 in a VPC) → API Gateway → Backend (EC2)
→ S3 uploads → Lambda → S3 compressed → Email with download link

## AWS Services
| Service | Purpose |
|---|---|
| EC2 | Hosts the website and backend |
| VPC | Network for the EC2 instance |
| API Gateway | Forwards requests to the backend on EC2 |
| S3 | One bucket for uploads, one for compressed images |
| Lambda | Compresses images, triggered by S3 |
| DynamoDB | Stores image details |
| SES | Sends the download email |
| IAM | Controls permissions |
| CloudWatch | Records Lambda logs |

## Security
- Download links expire.
- The demo website uses HTTP. HTTPS and API authentication are future improvements.

## Test Result
44,309 bytes compressed to 30,038 bytes (about 32% smaller).
