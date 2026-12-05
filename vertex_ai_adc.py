from litellm import completion

response = completion(
    model="vertex_ai/gemini-2.5-flash",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
)

print("=== Vertex AI (ADC認証) ===")
print(response.choices[0].message.content)
print(f"モデル: {response.model}")
print(f"トークン: {response.usage.total_tokens}")
