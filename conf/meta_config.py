from pydantic import BaseModel, ConfigDict
from typing import Literal
from pathlib import Path
import json


class ColumnConfig(BaseModel):
    name: str
    role: Literal["primary_key", "foreign_key", "dimension", "measure"]
    description: str
    alias: list[str]
    sync: bool
    model_config = ConfigDict(from_attributes=True)


class TableConfig(BaseModel):
    name: str
    role: Literal["dim", "fact"]
    description: str
    columns: list[ColumnConfig]
    model_config = ConfigDict(from_attributes=True)


class MetricsConfig(BaseModel):
    name: str
    description: str
    relevant_columns: list[str]
    alist: list[str]
    model_config = ConfigDict(from_attributes=True)


