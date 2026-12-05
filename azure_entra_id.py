from azure.identity import DefaultAzureCredential

from litellm import completion

credential = DefaultAzureCredential()
token = credential.get_token("https://cognitiveservices.azure.com/.default")

response = completion(
    model="azure/my-gpt-5-deployment",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    api_key=token.token,
    api_base="https://your-resource.openai.azure.com/",
    api_version="2024-12-01-preview",
)

print("=== Azure AI Foundry (Entra ID トークン認証) ===")
print(response.choices[0].message.content)
