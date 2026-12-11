from pydantic import BaseModel, ConfigDict
from pathlib import Path
from omegaconf import OmegaConf


class FileLoggingConfig(BaseModel):
    enable: bool
    level: str
    path: str
    rotation: str
    retention: str

    model_config = ConfigDict(from_attributes=True)


class ConsoleLoggingConfig(BaseModel):
    enable: bool
    level: str

    model_config = ConfigDict(from_attributes=True)


class LoggingConfig(BaseModel):
    file: FileLoggingConfig
    console: ConsoleLoggingConfig

    model_config = ConfigDict(from_attributes=True)


# 数据库配置
class DBConfig(BaseModel):
    host: str
    port: int
    user: str
    password: str
    database: str

    model_config = ConfigDict(from_attributes=True)


class QdrantConfig(BaseModel):
    host: str
    port: int
    embedding_size: int

    model_config = ConfigDict(from_attributes=True)


class EmbeddingConfig(BaseModel):
    api_key: str
    base_url: str
    model_name: str
    dimensions: int
    batch_size: int

    model_config = ConfigDict(from_attributes=True)


class ESConfig(BaseModel):
    host: str
    port: int
    index_name: str

    model_config = ConfigDict(from_attributes=True)


class LLMConfig(BaseModel):
    model_name: str
    api_key: str
    base_url: str

    model_config = ConfigDict(from_attributes=True)


class AppConfig(BaseModel):
    # 这里面的左侧必须跟app_config.yaml一致
    logging: LoggingConfig
    db_meta: DBConfig
    db_dw: DBConfig
    qdrant: QdrantConfig
    embedding: EmbeddingConfig
    es: ESConfig
    llm: LLMConfig

    model_config = ConfigDict(from_attributes=True)


config_file = Path(__file__).parent.joinpath('app_config.yaml')
context = OmegaConf.load(config_file)
app_config = AppConfig.model_validate(context)
