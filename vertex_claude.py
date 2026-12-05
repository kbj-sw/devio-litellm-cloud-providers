from litellm import completion

response = completion(
    model="vertex_ai/claude-sonnet-4-6@20250514",
    messages=[{"role": "user", "content": "Vertex AI経由でClaudeを使うメリットは？"}],
)

print(response.choices[0].message.content)
