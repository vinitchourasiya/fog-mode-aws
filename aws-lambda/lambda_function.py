import json
import os
import boto3

client = boto3.client("bedrock-runtime", region_name="us-west-2")
KEY = os.environ.get("FOG_KEY")


def _resp(code, body):
    return {"statusCode": code, "headers": {"Content-Type": "application/json"},
            "body": json.dumps(body)}


def lambda_handler(event, context):
    headers = {k.lower(): v for k, v in (event.get("headers") or {}).items()}
    if KEY and headers.get("x-fog-key") != KEY:
        return _resp(401, {"error": "unauthorized"})

    try:
        data = json.loads(event.get("body") or "{}")
    except ValueError:
        return _resp(400, {"error": "bad json"})

    prompt = (
        f"Train {data.get('trainNumber')} ({data.get('trainName')}) is predicted to be "
        f"{data.get('predictedDelayMin')} minutes late. Weather: {data.get('weather')}. "
        f"Connection risk: {data.get('connectionRiskLevel')} ({data.get('connectionRiskScore')}%). "
        "Write a short, friendly 2-sentence travel advice for the passenger."
    )
    try:
        r = client.converse(
            modelId="us.amazon.nova-lite-v1:0",
            messages=[{"role": "user", "content": [{"text": prompt}]}],
        )
        advice = r["output"]["message"]["content"][0]["text"]
    except Exception as e:
        return _resp(500, {"error": str(e)[:200]})

    return _resp(200, {"saved": True, "alerted": False, "advice": advice})