"""Vertex AI 認証パターン2: サービスアカウントキーファイル

GOOGLE_APPLICATION_CREDENTIALS 環境変数でサービスアカウントの
JSONキーファイルパスを指定する方法。
CI/CDやオンプレ環境で使われるパターン。
"""

import os

from litellm import completion

# 環境変数の設定
# export GOOGLE_APPLICATION_CREDENTIALS="/path/to/service-account.json"
# export VERTEXAI_PROJECT="your-gcp-project-id"
# export VERTEXAI_LOCATION="us-central1"

response = completion(
    model="vertex_ai/gemini-2.5-flash",
    messages=[{"role": "user", "content": "LiteLLMとは何ですか？一言で教えてください"}],
)

print("=== Vertex AI (サービスアカウントキーファイル認証) ===")
print(response.choices[0].message.content)
print(f"モデル: {response.model}")
print(f"トークン: {response.usage.total_tokens}")
