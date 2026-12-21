
# CloudCompress – AWS Architecture

## 1. Project Overview
CloudCompress is an AWS-powered image compression platform. Users upload images, AWS processes and compresses them, and users receive an email with a secure download link.

## 2. AWS Services

| Service | Responsibility |
|---|---|
| Amazon EC2 | Application hosting, if required |
| Amazon VPC | Network configuration |
| AWS IAM | Access and permissions |
| Amazon S3 | Original and compressed image storage |
| AWS Lambda | Automatic image compression |
| Amazon API Gateway | Backend API endpoints |
| Amazon DynamoDB | Image metadata and processing status |
| Amazon SES | Email notifications |
| Amazon CloudWatch | Logs and monitoring |

## 3. Application Workflow

1. User selects and uploads an image.
2. API Gateway handles the upload request.
3. Backend generates a secure S3 upload URL.
4. Original image is stored in S3.
5. S3 triggers AWS Lambda.
6. Lambda compresses the image.
7. Compressed image is saved in S3.
8. DynamoDB stores image details and status.
9. Amazon SES sends an email with a secure download link.
10. User downloads the compressed image.

## 4. Security
- Use IAM roles with least-privilege permissions.
- Keep S3 buckets private.
- Use temporary presigned URLs.
- Protect application configuration and credentials.

## 5. Monitoring
Amazon CloudWatch will be used to monitor Lambda execution, logs and errors.

## 6. Project Status
Day 1 – Initial architecture documentation.
