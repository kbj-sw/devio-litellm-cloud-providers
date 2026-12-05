import os

from litellm import completion

api_key = os.environ.get("MY_AZURE_API_KEY")

response = completion(
    model="azure/gpt-5.4-mini",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    api_key=api_key,
    api_base="https://your-resource.openai.azure.com/",
)

print("=== Azure AI Foundry (APIキー直接指定) ===")
print(response.choices[0].message.content)
