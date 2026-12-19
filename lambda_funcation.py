import json
import os
import uuid
from datetime import datetime, timezone
import boto3

dynamodb = boto3.resource("dynamodb")
TABLE_NAME = os.environ.get("TABLE_NAME", "QuickPulseEvents")
table = dynamodb.Table(TABLE_NAME)


def lambda_handler(event, context):
    for record in event.get("Records", []):
        raw_body = record.get("body", "{}")
        try:
            payload = json.loads(raw_body)
        except json.JSONDecodeError:
            payload = {"message": raw_body}

        item = {
            "EventId": str(uuid.uuid4()),
            "CreateAt": datetime.now(timezone.utc).isoformat(),
            "source": payload.get("source", "unknown"),
            "message": payload.get("message", ""),
            "status": "LOGGED",
        }
        table.put_item(Item=item)

    return {"statusCode": 200, "body": json.dumps({"status": "processed"})}
