from litellm import completion

response = completion(
    model="vertex_ai/gemini-2.5-flash",
    messages=[{"role": "user", "content": "Vertex AIの特徴を3つ挙げてください"}],
)

print(response.choices[0].message.content)
print(f"モデル: {response.model}")
print(f"トークン: {response.usage.prompt_tokens} + {response.usage.completion_tokens}")
