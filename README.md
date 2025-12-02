AWS S3 File Sync Tool (Python)

This project provides a fully automated Python tool for uploading and downloading files between a local directory and an AWS S3 bucket.
It is designed to support simple, reliable, and cloud-friendly file synchronization without requiring manual code modifications.

Features
Dynamic Upload

Automatically scans the selected local directory and uploads all files to a specified folder (prefix) in S3.
Maintains local folder structure, handles any number of files, and requires no manual updates when new files appear.

Selective Download / Sync

Downloads only new files from S3 to your local machine.
Existing files are not overwritten, ensuring safe incremental synchronization.

Automatic Path Handling

The script automatically builds correct paths for both local directories and nested S3 folder structures.

Simple Configuration

You only need to define:

Local input folder

S3 bucket name

S3 target prefix (folder)

Local output folder for downloads

All AWS authentication is managed using aws configure.

Requirements

Python 3.8+

AWS CLI installed and configured:

aws configure


Python packages:

pip install boto3

Upload Workflow

The script scans your selected local directory

Finds all files (including nested folders)

Uploads each file to S3 under the given prefix

Prints a confirmation for each uploaded file

Example:

Uploaded local_files/report.pdf → s3://my-bucket/data/report.pdf

Download / Sync Workflow

The script retrieves a list of objects in S3

Compares them with your local directory

Downloads only files that do not exist locally

Preserves folder structure during download

Example:

Downloaded s3://my-bucket/data/photo.jpg → output/photo.jpg

Folder Structure Example

Local:

local_folder/
    notes.txt
    invoices/
        january.pdf
        february.pdf


S3 target:

s3://bucket/prefix/notes.txt
s3://bucket/prefix/invoices/january.pdf
s3://bucket/prefix/invoices/february.pdf

Use Cases

Automated file uploads for cloud storage

Local-to-S3 backup

Syncing logs, images, documents, reports

Cloud-ready workflow for DevOps / Cloud Engineers

Lightweight alternative to AWS CLI sync for Python automation

Notes

Requires valid AWS credentials in ~/.aws/credentials

Local files are never overwritten during download

Folder structure is automatically preserved

License

MIT License

