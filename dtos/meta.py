from pydantic import BaseModel, ConfigDict
from typing import Any, Literal

# DTO（Data Transfer Object，数据传输对象）
# 专用于层与层之间传递数据，不与数据库绑定，也不直接暴露给 HTTP 层，而是在内部之间进行数据传输的中间对象。


class ColumnInfo(BaseModel):
    id: str
    name: str
    type: str
    role: Literal["primary_key", "foreign_key", "measure", "dimension"]
    examples: list[Any]
    description: str
    alias: list[str]
    table_id: str
    model_config = ConfigDict(from_attributes=True)


class ColumnMetric(BaseModel):
    column_id: str
    metric_id: str
    model_config = ConfigDict(from_attributes=True)


class TableInfo(BaseModel):
    id: str
    name: str
    role: Literal["dim", "fact"]
    description: str
    model_config = ConfigDict(from_attributes=True)


class ValueInfo(BaseModel):
    # es全文检索的时候使用
    id: str
    value: str
    column_id: str
    model_config = ConfigDict(from_attributes=True)


