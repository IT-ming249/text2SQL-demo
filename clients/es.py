import asyncio
from typing import Optional
from elasticsearch import AsyncElasticsearch
from conf import ESConfig, app_config


class ESClient:
    def __init__(self, es_config: ESConfig):
        self.es_config = es_config
        self.es_url = f"http://{self.es_config.host}:{self.es_config.port}"
        self.client = AsyncElasticsearch(self.es_url)

    async def close(self):
        await self.client.close()


es_client = ESClient(app_config.es)

if __name__ == '__main__':
    async def test():
        try:
            client = es_client.client
            index_name = "my-books"

            if await client.indices.exists(index=index_name):
                print(f"索引 {index_name} 已存在，跳过创建")
            else:
                await client.indices.create(
                    index=index_name,
                    mappings={
                        "properties": {
                            "name": {
                                "type": "text"
                            },
                            "author": {
                                "type": "text"
                            },
                            "release_date": {
                                "type": "date",
                                "format": "yyyy-MM-dd"
                            },
                            "page_count": {
                                "type": "integer"
                            }
                        }
                    },
                )
                print(f"索引 {index_name} 创建成功")
        finally:
            await es_client.close()

    asyncio.run(test())
