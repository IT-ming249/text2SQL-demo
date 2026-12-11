from time import perf_counter

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from conf import app_config
from pydantic import SecretStr


def check_embedding_connection() -> bool:
    try:
        start = perf_counter()
        embeddings = OpenAIEmbeddings(
            model=app_config.embedding.model_name,
            base_url=app_config.embedding.base_url,
            api_key=SecretStr(app_config.embedding.api_key),
            dimensions=app_config.embedding.dimensions,
            chunk_size=app_config.embedding.batch_size,
            check_embedding_ctx_length=False,
        )
        vector = embeddings.embed_query("向量模型连通性测试")
        elapsed = perf_counter() - start
    except Exception as exc:
        print(f"向量模型连接失败: {type(exc).__name__}: {exc}")
        return False

    expected_dimensions = app_config.embedding.dimensions
    if len(vector) != expected_dimensions:
        print(f"向量模型连接成功，但维度不匹配: 实际 {len(vector)}，期望 {expected_dimensions}")
        return False

    print(
        f"向量模型连接成功: model={app_config.embedding.model_name}, "
        f"dimensions={len(vector)}, elapsed={elapsed:.2f}s"
    )
    return True


def main():
    print("Hello from text2SQL!")
    llm = ChatOpenAI(
        base_url=app_config.llm.base_url,
        api_key=SecretStr(app_config.llm.api_key),
        model=app_config.llm.model_name
    )
    result = llm.invoke("你是谁？")
    print(result)


if __name__ == '__main__':
    check_embedding_connection()
