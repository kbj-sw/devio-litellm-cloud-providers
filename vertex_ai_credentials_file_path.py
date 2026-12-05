from litellm import completion

SA_KEY_PATH = "/path/to/service-account.json"

response = completion(
    model="vertex_ai/gemini-2.5-flash",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    vertex_credentials=SA_KEY_PATH,
    vertex_project="your-project-id",
    vertex_location="us-central1",
)

print("=== Vertex AI (JSONキーファイルパス指定) ===")
print(response.choices[0].message.content)
