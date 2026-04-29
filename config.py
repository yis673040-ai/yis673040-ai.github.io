import os

# 使用 OpenAI 兼容的 LLM（可换为其他模型）
LLM_MODEL = "gpt-3.5-turbo"
LLM_API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key")
LLM_BASE_URL = os.getenv("OPENAI_BASE_URL", None)  # 可选

# 向量数据库配置（示例使用本地 Chroma）
VECTOR_DB_PATH = "./chroma_db"
EMBEDDING_MODEL = "text-embedding-ada-002"