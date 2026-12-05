from litellm import embedding

response = embedding(
    model="bedrock/amazon.titan-embed-text-v2:0",
    input=["Amazon Bedrockを使った埋め込み生成"],
)

print(f"次元数: {len(response.data[0]['embedding'])}")
print(f"トークン数: {response.usage.total_tokens}")
