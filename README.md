# CloudCompress

An AWS-powered image compression web app. Upload an image, and a
compressed version is sent to you as a temporary download link by email.

## Features
- Upload JPG, PNG or WebP images (max 5 MB)
- Automatic compression
- Download link by email

## AWS Services
EC2, VPC, IAM, S3, Lambda, API Gateway, DynamoDB, SES, CloudWatch

## How It Works
1. The user uploads an image on the website (EC2).
2. The request goes through API Gateway to Lambda.
3. Lambda compresses the image, and S3 stores it.
4. DynamoDB records the image details.
5. SES emails the download link.

## Setup Note
Set `API_URL` in `frontend/script.js` to your API Gateway URL
before running the project.

## Documentation
See `aws/architecture.md` for details.
