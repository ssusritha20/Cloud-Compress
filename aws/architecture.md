# CloudCompress Architecture

## Overview
CloudCompress is a web application that compresses an uploaded image
and emails the user a temporary download link.

## Flow
User → Website (EC2 inside a VPC) → API Gateway → Lambda
Lambda → S3 (images)
Lambda → DynamoDB (image details)
Lambda → SES → Email with download link
Lambda → CloudWatch (logs)

1. The user opens the website hosted on EC2.
2. The user uploads an image, and the request goes through API Gateway.
3. Lambda processes and compresses the image.
4. S3 stores the images.
5. DynamoDB keeps a record of each image.
6. SES emails a temporary download link.
7. The user downloads the compressed image before the link expires.

## AWS Services
| Service | Purpose |
|---|---|
| EC2 | Hosts the website |
| VPC | Provides the network for the EC2 instance |
| IAM | Controls what each service is allowed to do |
| S3 | Stores images |
| Lambda | Compresses images and runs backend logic |
| API Gateway | Connects the website to Lambda |
| DynamoDB | Stores image details |
| SES | Sends the download email |
| CloudWatch | Records Lambda logs |

## Security
- Downloads use a temporary link that expires.
- The API URL is left blank in the public frontend code.
- The demo website uses HTTP. HTTPS is a future improvement.

## Test Result
| Original | Compressed | Reduction |
|---|---|---|
| 44,309 bytes | 30,038 bytes | About 32% |
