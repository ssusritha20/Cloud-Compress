# CloudCompress

An AWS-powered web application that compresses an uploaded image
and emails the user a temporary download link.

## Features
- Upload JPG, PNG or WebP images (max 5 MB)
- Automatic compression
- Download link by email

## AWS Services
EC2, VPC, IAM, S3, Lambda, API Gateway, DynamoDB, SES, CloudWatch

## How It Works
1. The user uploads an image on the website (EC2).
2. The request goes through API Gateway to the backend on EC2.
3. The backend saves the image in the uploads bucket (S3).
4. S3 triggers Lambda, which compresses the image.
5. The compressed image is saved in a second S3 bucket.
6. The user receives a temporary download link by email.

## Setup Note
Set `API_URL` in `frontend/script.js` to your API Gateway URL
before running the project.

## Documentation
See `aws/architecture.md` for details.
