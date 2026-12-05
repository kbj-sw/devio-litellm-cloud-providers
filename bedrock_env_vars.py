from litellm import completion

response = completion(
    model="bedrock/jp.anthropic.claude-sonnet-4-6",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
)

print("=== Bedrock (環境変数認証) ===")
print(response.choices[0].message.content)
print(f"モデル: {response.model}")
print(f"トークン: {response.usage.total_tokens}")
