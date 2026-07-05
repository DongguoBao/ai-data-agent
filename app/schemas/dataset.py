# 存放数据结构定义
# Pydantic 是 Python 中最主流的数据验证、数据解析库，核心基于 Python 类型提示（type hints），自动做类型校验、数据转换、错误提示。
# 简单说：给数据定规则，自动校验输入是否合法。
'''
AskRequest(BaseModel)
QueryRequest
DatasetProfileResponse
UploadDatasetResponse
'''
from pydantic import BaseModel

# 定义请求模型
class AskRequest(BaseModel):
    dataset_id: str
    question: str
    
class QueryRequest(BaseModel):
    sql: str
