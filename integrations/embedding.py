import asyncio
import dashscope
from conf import app_config
from typing import Literal

DASHSCOPE_API_KEY = app_config.embedding.api_key
EMBEDDING_MODEL = app_config.embedding.model_name
EMBEDDING_DIMENSION = 1024
EMBEDDING_BATCH_SIZE = 20


async def generate_texts_embeddings(
    texts: list[str],
    text_type: Literal["query", "document"] = "document",
) -> list[list[float]]:
    """把一批文本转成稠密向量，返回顺序与输入一致。

    text_type: 建索引用 "document"，检索用 "query"（模型内部用不同前缀编码，
    两边必须按用途区分，否则召回质量会下降）。
    """
    if not texts:
        return []
    if not DASHSCOPE_API_KEY:
        raise RuntimeError("未配置 DASHSCOPE_API_KEY，请检查 03Embedding/.env")

    vectors: list[list[float]] = []
    for start in range(0, len(texts), EMBEDDING_BATCH_SIZE):
        batch = texts[start:start + EMBEDDING_BATCH_SIZE]
        response = await asyncio.to_thread(
            dashscope.TextEmbedding.call,
            model=EMBEDDING_MODEL,
            input=batch,
            dimension=EMBEDDING_DIMENSION,
            text_type=text_type,
            api_key=DASHSCOPE_API_KEY,
        )
        if response.status_code != 200:
            raise RuntimeError(
                f"embedding 调用失败: {response.status_code} {response.code} {response.message}"
            )
        items = response.output["embeddings"]
        vectors.extend(item["embedding"] if isinstance(item, dict) else item for item in items)

    if len(vectors) != len(texts):
        raise RuntimeError(f"向量数量不匹配: 期望 {len(texts)}，实际 {len(vectors)}")
    dims = {len(v) for v in vectors}
    if dims != {EMBEDDING_DIMENSION}:
        raise RuntimeError(f"向量维度异常: 期望 {EMBEDDING_DIMENSION}，实际 {dims}")
    return vectors


if __name__ == '__main__':
    async def test():
        query = ["你好"]
        vector = await generate_texts_embeddings(query, text_type="query")
        print(vector)
    asyncio.run(test())

