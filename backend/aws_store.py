"""AWS add-on for Fog Mode: calls an AWS Lambda that uses Amazon Bedrock
to write passenger advice. Silent no-op if AWS credentials are not set."""
import json
import os

REGION = os.getenv("AWS_REGION", "us-west-2")
LAMBDA_NAME = os.getenv("FOG_LAMBDA_NAME", "fog-mode-test")
_client = None


def _lambda():
    global _client
    if _client is None:
        import boto3
        _client = boto3.client("lambda", region_name=REGION)
    return _client


def _slim(resp):
    return {k: resp.get(k) for k in (
        "trainNumber", "trainName", "currentStation", "nextStation", "predictedDelayMin",
        "weather", "connectionRiskScore", "connectionRiskLevel", "isLive")}


def bedrock_advice(resp):
    """Returns Bedrock-written advice text, or None if AWS is unavailable."""
    print("aws_store.record called, key set:", bool(os.getenv("AWS_ACCESS_KEY_ID")))
    if not os.getenv("AWS_ACCESS_KEY_ID"):
        return None
    try:
        payload = {"body": json.dumps(_slim(resp), default=str)}
        r = _lambda().invoke(FunctionName=LAMBDA_NAME, Payload=json.dumps(payload))
        out = json.loads(r["Payload"].read().decode())
        body = json.loads(out.get("body", "{}"))
        advice = body.get("advice")
        print(f"AWS Lambda + Bedrock advice: {advice}")
        return advice
    except Exception as e:
        print(f"AWS Lambda call failed: {e}")
        return None


def record(resp):
    advice = bedrock_advice(resp)
    if advice:
        resp["awsAdvice"] = advice


def history(train_number, limit=10):
    return []