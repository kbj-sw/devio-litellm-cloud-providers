from litellm import embedding

texts = ["クラウドコンピューティング", "機械学習の応用例"]

response = embedding(
    model="vertex_ai/text-multilingual-embedding-002",
    input=texts,
)

print(f"次元数: {len(response.data[0]['embedding'])}")
print(f"ベクトル数: {len(response.data)}")
print(f"トークン数: {response.usage.total_tokens}")
