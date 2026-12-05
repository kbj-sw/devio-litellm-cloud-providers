from litellm import completion

response = completion(
    model="bedrock/anthropic.claude-sonnet-4-6",
    messages=[{"role": "user", "content": "Amazon Bedrockの特徴を3つ挙げてください"}],
)

print(response.choices[0].message.content)
print(f"入力トークン: {response.usage.prompt_tokens}")
print(f"出力トークン: {response.usage.completion_tokens}")
