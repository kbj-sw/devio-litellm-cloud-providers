import boto3
from litellm import completion

sts_client = boto3.client("sts")
assumed_role = sts_client.assume_role(
    RoleArn="arn:aws:iam::123456789012:role/your-role",
    RoleSessionName="litellm-session",
)
credentials = assumed_role["Credentials"]

response = completion(
    model="bedrock/anthropic.claude-sonnet-4-6-20250514-v1:0",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    aws_access_key_id=credentials["AccessKeyId"],
    aws_secret_access_key=credentials["SecretAccessKey"],
    aws_session_token=credentials["SessionToken"],
    aws_region_name="us-east-1",
)

print("=== Bedrock (AssumeRole + 一時クレデンシャル) ===")
print(response.choices[0].message.content)
