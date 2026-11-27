import boto3
from botocore.exceptions import BotoCoreError, ClientError


BUCKET_NAME = "your-security-log-bucket"

FILE_NAME = "logs/security_logs.json"

S3_FILE_NAME = "security_logs.json"


def upload_logs():

    try:

        s3 = boto3.client("s3")

        s3.upload_file(
            FILE_NAME,
            BUCKET_NAME,
            S3_FILE_NAME
        )

        print("Logs uploaded to AWS S3 successfully.")

    except FileNotFoundError:

        print("Log file not found.")

    except (BotoCoreError, ClientError) as error:

        print("AWS error:", error)


if __name__ == "__main__":

    upload_logs()