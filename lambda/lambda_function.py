import io
import os
import uuid
import urllib.parse
from datetime import datetime, timezone
import boto3
from botocore.config import Config
from PIL import Image, ImageOps

REGION = "ap-south-1"
OUTPUT_BUCKET = "cloudcompress-compressed-susritha"

s3 = boto3.client("s3", region_name=REGION,
                  config=Config(signature_version="s3v4",
                                s3={"addressing_style": "virtual"}))
table = boto3.resource("dynamodb", region_name=REGION).Table("CloudCompressImages")
ses = boto3.client("ses", region_name=REGION)

def lambda_handler(event, context):
    # Find the uploaded file
    record = event["Records"][0]["s3"]
    bucket = record["bucket"]["name"]
    key = urllib.parse.unquote_plus(record["object"]["key"])

    # Download and open it
    obj = s3.get_object(Bucket=bucket, Key=key)
    original = obj["Body"].read()
    receiver = obj["Metadata"].get("email", os.environ["RECEIVER_EMAIL"])
    image = ImageOps.exif_transpose(Image.open(io.BytesIO(original)))

    # White background for transparent images
    image = image.convert("RGBA")
    background = Image.new("RGB", image.size, "white")
    background.paste(image, mask=image.getchannel("A"))

    # Compress and save
    output = io.BytesIO()
    background.save(output, "JPEG", quality=60, optimize=True)
    data = output.getvalue()
    new_key = key.rsplit(".", 1)[0] + "-compressed.jpg"
    s3.put_object(Bucket=OUTPUT_BUCKET, Key=new_key,
                  Body=data, ContentType="image/jpeg")

    # Save details in DynamoDB
    table.put_item(Item={
        "imageId": str(uuid.uuid4()),
        "fileName": key,
        "compressedName": new_key,
        "originalSize": len(original),
        "compressedSize": len(data),
        "createdAt": datetime.now(timezone.utc).isoformat()
    })

    # Temporary download link (up to 1 hour)
    link = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": OUTPUT_BUCKET, "Key": new_key},
        ExpiresIn=3600)

    # Email the link
    ses.send_email(
        Source=os.environ["SENDER_EMAIL"],
        Destination={"ToAddresses": [receiver]},
        Message={
            "Subject": {"Data": "Your compressed image is ready"},
            "Body": {"Text": {"Data":
                f"{key}\n{len(original)} bytes -> {len(data)} bytes\n\n"
                f"Download (link expires within 1 hour):\n{link}"}}
        })

    return {"statusCode": 200, "file": new_key}