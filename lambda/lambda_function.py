import io
import urllib.parse
import boto3
from PIL import Image, ImageOps

s3 = boto3.client("s3")
OUTPUT_BUCKET = "cloudcompress-compressed-susritha"

def lambda_handler(event, context):
    # Which file was uploaded?
    record = event["Records"][0]["s3"]
    bucket = record["bucket"]["name"]
    key = urllib.parse.unquote_plus(record["object"]["key"])

    # Download the image into memory
    original = s3.get_object(Bucket=bucket, Key=key)["Body"].read()

    # Open it and fix phone photo rotation
    image = ImageOps.exif_transpose(Image.open(io.BytesIO(original)))

    # JPEG has no transparency, so use a white background
    image = image.convert("RGBA")
    background = Image.new("RGB", image.size, "white")
    background.paste(image, mask=image.getchannel("A"))

    # Compress
    output = io.BytesIO()
    background.save(output, "JPEG", quality=60, optimize=True)

    # Save to the second bucket
    new_key = key.rsplit(".", 1)[0] + "-compressed.jpg"
    s3.put_object(Bucket=OUTPUT_BUCKET, Key=new_key,
                  Body=output.getvalue(), ContentType="image/jpeg")

    print(f"{key}: {len(original)} -> {output.tell()} bytes")
    return {"statusCode": 200, "file": new_key}