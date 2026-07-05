import sys
from pathlib import Path
# 将项目根目录加入 sys.path，确保直接运行 python app/main.py 时也能正确导入
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI,File,HTTPException,UploadFile
from fastapi.staticfiles import StaticFiles
from app.schemas.dataset import AskRequest, QueryRequest
from app.services.data_service import get_dataset_profile, save_uploaded_dataset,load_dataset
from app.services.query_service import query_dataframe
from app.utils.response import success_response,general_exception_handler,http_exception_handler

import uvicorn
import pandas as pd

# 定义 FastAPI 应用实例，添加基本的元信息
app = FastAPI(
    title="AI Data Agent",
    description="A learning project for building data analysis APIs with FastAPI.",
    version="0.1.0",
)

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

# http://127.0.0.1:8000/static/index.html
app.mount("/static",StaticFiles(directory="app/static"),name="static")

@app.get("/health")
async def health_check():
    return success_response(
        data={"status": "ok"},
        message="服务正在运行",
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
    
@app.post("/datasets/{dataset_id}/query")
async def query_dataset(dataset_id: str, request: QueryRequest):
    df = load_dataset(dataset_id)
    query_result = query_dataframe(df, request.sql)

    return success_response(
        data = {
            "dataset_id": dataset_id,
            "query": query_result,
        }
    )


# uv run uvicorn app.main:app --reload
if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)