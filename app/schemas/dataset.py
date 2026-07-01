# 存放数据结构定义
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
