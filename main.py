import boto3
import os

BUCKET = "documents-special"
s3 = boto3.client("s3")

def upload_folder(local_folder, s3_prefix="folder/"):
    """Upload all files from local folder to S3"""
    for root, dirs, files in os.walk(local_folder):
        for file in files:
            local_path = os.path.join(root, file)
            # we create an S3 key while maintaining the folder structure
            relative_path = os.path.relpath(local_path, local_folder)
            s3_key = os.path.join(s3_prefix, relative_path).replace("\\", "/")  # Windows fix
            s3.upload_file(local_path, BUCKET, s3_key)
            print(f"Uploaded {local_path} -> s3://{BUCKET}/{s3_key}")

def list_files(prefix="folder/"):
    response = s3.list_objects_v2(Bucket=BUCKET, Prefix=prefix)
    if "Contents" not in response:
        print("No files in folder.")
        return []
    files = [obj["Key"] for obj in response["Contents"]]
    print("Files in folder:")
    for f in files:
        print(" -", f)
    return files

def download_all_files(prefix="folder/"):
    keys = list_files(prefix)
    if not keys:
        return
    local_folder = prefix.rstrip("/")
    if not os.path.exists(local_folder):
        os.makedirs(local_folder)
    for key in keys:
        file_name = key.split("/")[-1]
        local_path = os.path.join(local_folder, file_name)
        s3.download_file(BUCKET, key, local_path)
        print(f"Downloaded {key} -> {local_path}")

# --- EXAMPLE USE ---
if __name__ == "__main__":
    # Upload all files from local 'do_upload' folder
    upload_folder("do_upload", "folder/")

    # Listing files in S3
    list_files("folder/")

    # Download all files from a folder
    download_all_files("folder/")
