import boto3
from botocore.exceptions import ClientError

region_name = "us-east-1"
bucket_name = "suvat-26"
table_name = "HW3DemoTable"


def list_s3_objects():
    s3 = boto3.client("s3", region_name=region_name)
    print("=== Part 4: Boto3 Script Execution ===\n")
    print(f"Listing objects in S3 bucket: {bucket_name}")
    try:
        response = s3.list_objects_v2(Bucket=bucket_name)
        if "Contents" not in response:
            print("Bucket is empty.")
        else:
            for obj in response["Contents"]:
                print(f" - {obj['Key']} ({obj['Size']} bytes)")
    except ClientError as e:
        print("Error listing objects:", e)


def create_dynamodb_table():
    dynamodb = boto3.client("dynamodb", region_name=region_name)
    print(f"\nCreating DynamoDB table: {table_name}")
    try:
        response = dynamodb.create_table(
            TableName=table_name,
            AttributeDefinitions=[
                {"AttributeName": "UserId", "AttributeType": "S"}
            ],
            KeySchema=[
                {"AttributeName": "UserId", "KeyType": "HASH"}
            ],
            BillingMode="PAY_PER_REQUEST"
        )
        waiter = dynamodb.get_waiter("table_exists")
        waiter.wait(TableName=table_name)
        print("Table status: ACTIVE")
    except dynamodb.exceptions.ResourceInUseException:
        print(f"Table {table_name} already exists.")


def insert_item():
    dynamodb = boto3.client("dynamodb", region_name=region_name)
    print(f"\nInserting item into table: {table_name}")
    try:
        response = dynamodb.put_item(
            TableName=table_name,
            Item={
                "UserId": {"S": "user-001"},
                "Name": {"S": "Test User"},
                "Score": {"N": "100"}
            }
        )
        print("Item inserted. HTTPStatusCode:",
              response["ResponseMetadata"]["HTTPStatusCode"])
    except ClientError as e:
        print("Error inserting item:", e)


if __name__ == "__main__":
    list_s3_objects()
    create_dynamodb_table()
    insert_item()
    print("\n=== Script completed ===")