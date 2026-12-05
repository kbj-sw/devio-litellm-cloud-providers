from litellm import completion

response = completion(
    model="bedrock/jp.anthropic.claude-sonnet-4-6",
    messages=[{"role": "user", "content": "クロスリージョン推論のメリットを教えてください"}],
)

print(response.choices[0].message.content)
