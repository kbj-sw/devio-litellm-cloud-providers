from litellm import completion

response = completion(
    model="bedrock/jp.anthropic.claude-sonnet-4-6",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    aws_profile_name="your-profile",
    aws_region_name="ap-northeast-1",
)

print("=== Bedrock (Profile認証) ===")
print(response.choices[0].message.content)
