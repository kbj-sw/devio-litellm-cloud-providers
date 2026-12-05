from litellm import completion

response = completion(
    model="bedrock/apac.amazon.nova-pro-v1:0",
    messages=[{"role": "user", "content": "Amazon Novaについて簡単に教えてください"}],
)

print(response.choices[0].message.content)
