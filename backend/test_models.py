import boto3

c = boto3.client("bedrock-runtime", region_name="us-west-2")
models = [
    "us.anthropic.claude-haiku-4-5-20251001-v1:0",
    "us.anthropic.claude-sonnet-4-5-20250929-v1:0",
    "us.anthropic.claude-3-5-haiku-20241022-v1:0",
    "us.anthropic.claude-3-7-sonnet-20250219-v1:0",
    "us.amazon.nova-micro-v1:0",
    "us.amazon.nova-pro-v1:0",
    "us.meta.llama3-3-70b-instruct-v1:0",
]
for m in models:
    try:
        r = c.converse(modelId=m, messages=[{"role": "user", "content": [{"text": "Say hi"}]}])
        print("WORKS:", m, "->", r["output"]["message"]["content"][0]["text"])
    except Exception as e:
        print("NO   :", m, "->", str(e)[:80])