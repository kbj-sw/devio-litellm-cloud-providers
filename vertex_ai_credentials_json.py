import os

from litellm import completion

# Secrets Manager等からJSONキーを取得する想定
service_account_json = os.environ.get("VERTEX_SA_JSON", {})

response = completion(
    model="vertex_ai/gemini-2.5-flash",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
    vertex_credentials=service_account_json,
    vertex_project="your-gcp-project-id",
    vertex_location="us-central1",
)

print("=== Vertex AI (JSONキー直接指定) ===")
print(response.choices[0].message.content)
