from litellm import completion

response = completion(
    model="bedrock/anthropic.claude-sonnet-4-6-20250514-v1:0",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    aws_profile_name="my-sso-profile",
    aws_region_name="us-east-1",
)

print("=== Bedrock (SSO認証) ===")
print(response.choices[0].message.content)
