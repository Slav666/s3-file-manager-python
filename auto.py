import boto3
import os

# Inicjalizacja klienta S3
s3 = boto3.client("s3")

BUCKET = "twoj-bucket-nazwa"

# --- UPLOAD ---
def upload_file(local_path, s3_key):
    s3.upload_file(local_path, BUCKET, s3_key)
    print(f"Uploaded {local_path} -> s3://{BUCKET}/{s3_key}")

# --- DOWNLOAD ---
def download_file(s3_key, local_path):
    s3.download_file(BUCKET, s3_key, local_path)
    print(f"Downloaded s3://{BUCKET}/{s3_key} -> {local_path}")

# --- LIST FILES ---
def list_files(prefix=""):
    response = s3.list_objects_v2(Bucket=BUCKET, Prefix=prefix)
    if "Contents" not in response:
        print("Bucket is empty.")
        return

    print("Files in bucket:")
    for obj in response["Contents"]:
        print(" -", obj["Key"])


# --- PRZYKŁADOWE UŻYCIE ---
if __name__ == "__main__":
    # 1. upload
    upload_file("test.txt", "folder/test.txt")

    # 2. list
    list_files("folder/")

    # 3. download
    download_file("folder/test.txt", "pobrane_test.txt")
