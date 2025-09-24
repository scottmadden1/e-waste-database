import os
import json
import logging
from decimal import Decimal

import boto3
from botocore.exceptions import ClientError

# --- config ---
TABLE_NAME = os.environ.get("TABLE_NAME", "e-waste-database")  # set this in CDK
CORS_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",        # adjust if you want a specific origin
    "Access-Control-Allow-Headers": "*",
    "Access-Control-Allow-Methods": "GET,OPTIONS",
}

# DynamoDB client/resource is created once per container
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

def _json_default(o):
    """Make DynamoDB types (e.g., Decimal, sets) JSON-serializable."""
    if isinstance(o, Decimal):
        # choose float or str depending on your needs
        return float(o)
    if isinstance(o, set):
        return list(o)
    raise TypeError(f"Object of type {type(o).__name__} is not JSON serializable")

def handler(event, context):
    # Parse query string params (Lambda proxy integration)
    params = event.get("queryStringParameters") or {}
    item_name = params.get("item_name")

    if not item_name:
        return {
            "statusCode": 400,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": "Missing required query parameter: item_name"})
        }

    try:
        resp = table.get_item(Key={"name": item_name})  # assumes PK is 'item_name'
        item = resp.get("Item")

        if not item:
            return {
                "statusCode": 404,
                "headers": CORS_HEADERS,
                "body": json.dumps({"error": f"No item found with item_name={item_name}"})
            }

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps(item, default=_json_default)
        }

    except ClientError as e:
        logging.exception("DynamoDB ClientError")
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": e.response.get('Error', {}).get('Message', str(e))})
        }
    except Exception as e:
        logging.exception("Unhandled error")
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps({"error": str(e)})
        }
