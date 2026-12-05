from litellm import embedding

response = embedding(
    model="azure/my-embedding-deployment",
    input=["Azure AI Foundryによる埋め込み生成"],
)

print(f"次元数: {len(response.data[0]['embedding'])}")
print(f"トークン数: {response.usage.total_tokens}")
