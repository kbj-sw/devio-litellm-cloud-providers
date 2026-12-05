from litellm import completion

# IAMロールが付与された環境であれば、リージョンだけ指定すればOK
# export AWS_REGION_NAME="ap-northeast-1"

response = completion(
    model="bedrock/jp.anthropic.claude-sonnet-4-6",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
)

print("=== Bedrock (IAMロール認証) ===")
print(response.choices[0].message.content)
