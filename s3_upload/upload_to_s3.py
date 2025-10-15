import boto3
import os
import yaml

# Load config
with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

region = config["aws"]["region"]
bucket_name = config["aws"]["bucket_name"]
structured_path = config["aws"]["structured_path"]
unstructured_path = config["aws"]["unstructured_path"]

s3 = boto3.client("s3", region_name=region)

def upload_folder(local_folder, s3_prefix):
    for root, _, files in os.walk(local_folder):
        for file in files:
            local_path = os.path.join(root, file)
            s3_key = f"{s3_prefix}{file}"
            print(f"Uploading {local_path} → s3://{bucket_name}/{s3_key}")
            s3.upload_file(local_path, bucket_name, s3_key)
    print("✅ Upload complete")

if __name__ == "__main__":
    upload_folder("../data/structured", structured_path)
    upload_folder("../data/unstructured", unstructured_path)