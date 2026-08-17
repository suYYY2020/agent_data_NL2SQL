# from pathlib import Path
# from dataclasses import dataclass
# from omegaconf import OmegaConf
#
# #__file__ 就是当前文件的绝对路径
# #print(__file__)
# #python里的相对路径是相对于执行这个python程序时所处的路径，启动于python程序时的目录
#
# @dataclass
# class Address:
#     city: str
#     street: str
#
# @dataclass
# class AppConfig:
#     name: str
#     age: int
#     height: float
#     address: Address
#
# config_file = Path(__file__).parents[2] / 'conf'/ 'app_config.yaml'
# content = OmegaConf.load(config_file)
# # print(type(conf))
# # print(conf['name'])
#
# schema = OmegaConf.structured(AppConfig)
#
# app_config: AppConfig = OmegaConf.to_object(OmegaConf.merge(schema, content) )
#
# print(app_config.name)
# print(app_config.address.city)
#
#
#
# # @dataclass
# # class MyConfig:
# #     port: int = 80
# #     host: str = "localhost"
# # # For strict typing purposes, prefer OmegaConf.structured() when creating structured configs
# # conf = OmegaConf.structured(MyConfig)
# #
# # conf_obj: MyConfig = OmegaConf.to_object(conf)
#

# 日志配置
from dataclasses import dataclass
from pathlib import Path

from omegaconf import OmegaConf

@dataclass
class File:
    enable: bool
    level: str
    path: str
    rotation: str
    retention: str

@dataclass
class Console:
    enable: bool
    level: str

@dataclass
class LoggingConfig:
    file: File
    console: Console

# 数据库配置
@dataclass
class DBConfig:
    host: str
    port: int
    user: str
    password: str
    database: str

@dataclass
class QdrantConfig:
    host: str
    port: int
    embedding_size: int

@dataclass
class EmbeddingConfig:
    host: str
    port: int
    model: str

@dataclass
class ESConfig:
    host: str
    port: int
    index_name: str

@dataclass
class LLMConfig:
    model_name: str
    api_key: str
    base_url: str

@dataclass
class AppConfig:
    logging: LoggingConfig
    db_meta: DBConfig
    db_dw: DBConfig
    qdrant: QdrantConfig
    embedding: EmbeddingConfig
    es: ESConfig
    llm: LLMConfig

config_file = Path(__file__).parents[2] / 'conf' / 'app_config.yaml'
context = OmegaConf.load(config_file)
schema = OmegaConf.structured(AppConfig)
app_config: AppConfig = OmegaConf.to_object(OmegaConf.merge(schema, context))

# if __name__ == '__main__':
#     print(app_config.logging.file.path)

