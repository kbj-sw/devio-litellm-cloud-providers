from litellm import completion

# ユーザー割り当てマネージドIDの場合は追加で:
# export AZURE_CLIENT_ID="your-managed-identity-client-id"

response = completion(
    model="azure/my-gpt-5-deployment",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
)

print("=== Azure AI Foundry (マネージドID認証) ===")
print(response.choices[0].message.content)
