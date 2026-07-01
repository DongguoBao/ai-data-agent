from fastapi import FastAPI,File,HTTPException,UploadFile
from app.schemas.dataset import AskRequest
from app.services.data_service import get_dataset_profile, save_uploaded_dataset

import uvicorn
import pandas as pd

# 定义 FastAPI 应用实例，添加基本的元信息
app = FastAPI(
    title="AI Data Agent",
    description="A learning project for building data analysis APIs with FastAPI.",
    version="0.1.0",
)


# 定义统一的成功响应格式
def success_response(data: dict,message: str = ""):
    return {
        "success": True,
        "data": data,
        "message": message
    }


@app.get("/health")
async def health_check():
    return success_response(
        data={"status": "ok"},
        message="Service is running",
    )

@app.get("/version")
async def get_version():
    return success_response(
        data={
            "name": "ai-data-agent",
            "version": app.version
        }
    )

# echo 接口，接收一个消息并返回相同的消息
@app.post("/echo")
async def echo_message(message: str):
    return success_response(
        data={"message": message}
    )

# 搜索数据集接口
@app.get("/search")
async def search_dataset(keyword: str, limit: int = 10):
    return success_response(
        data={
            "keyword": keyword,
            "limit": limit,
            "items": []
        }
    )
    
@app.get("/datasets/{dataset_id}")
async def get_dataset(dataset_id: str):
    return success_response(
        data={
            "dataset_id": dataset_id,
            "status": "found",
        }
    )
    
@app.post("/ask")
async def ask_question(request: AskRequest):
    # 这里可以添加实际的问答逻辑，目前返回固定答案
    return success_response(
        data={
            "dataset_id": request.dataset_id,
            "question": request.question,
            "answer": "这里后续会接入 LLM",
        }
    )
    
    
# 上传文件接口
@app.post("/datasets/upload")
async def upload_dataset(file: UploadFile = File(...)):
    result = await save_uploaded_dataset(file)
    
    return success_response(
        data=result,
        message="文件上传成功",
    )
    
@app.get("/datasets/{dataset_id}/profile")
async def dataset_profile(dataset_id: str):
    result = get_dataset_profile(dataset_id)

    return success_response(data=result)
    
# uv run uvicorn app.main:app --reload
# if __name__ == "__main__":
#     uvicorn.run('main:app', host="127.0.0.1", port=8080)