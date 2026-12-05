from litellm import completion

response = completion(
    model="azure/my-gpt-5-deployment",
    messages=[{"role": "user", "content": "Azure AI Foundryの特徴を3つ挙げてください"}],
)

print(response.choices[0].message.content)
print(f"モデル: {response.model}")
