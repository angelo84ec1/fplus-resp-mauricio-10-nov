import boto3

# Set up your credentials via environment variables, or directly in code
# boto3 will use your AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and AWS_DEFAULT_REGION automatically
session = boto3.Session(
    aws_access_key_id="",
    aws_secret_access_key="",
)

s3 = session.client('s3')

# Example: List objects in a specific S3 bucket
response = s3.get_bucket_lifecycle_configuration(Bucket='imagenesfranquiciaplusws')
print(response)
