import base64

from litellm import image_generation

response = image_generation(
    model="vertex_ai/imagen-3.0-generate-002",
    prompt="夕焼けの富士山、日本画風",
    n=1,
)

image_data = response.data[0]["b64_json"]
with open("imagen_output.png", "wb") as f:
    f.write(base64.b64decode(image_data))
