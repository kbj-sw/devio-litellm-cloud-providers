from litellm import completion

response = completion(
    model="azure/my-gpt-5-deployment",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
)

print("=== Azure AI Foundry (APIキー認証) ===")
print(response.choices[0].message.content)
print(f"モデル: {response.model}")
print(f"トークン: {response.usage.total_tokens}")
