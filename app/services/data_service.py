# 负责数据处理逻辑
'''
保存上传文件
生成 dataset_id，数据集的唯一标识，上传后的 CSV 文件编号
    ~ UUID 全称：通用唯一识别码
读取 CSV
计算 profile
检查文件是否存在
'''

from uuid import uuid4
from pathlib import Path

import pandas as pd
from fastapi import HTTPException, UploadFile

# DATA_DIR 用于存储上传的数据集文件，确保目录存在
DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

# get_dataset_path：根据 dataset_id 找 CSV 文件
def get_dataset_path(dataset_id: str) -> Path:
    path = DATA_DIR/f"{dataset_id}.csv"
    
    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail='文件不存在',
        )
    return path
    
# profile_dataframe：生成数据画像
# 封装分析代码
def profile_dataframe(df: pd.DataFrame) -> dict:
    # df.select_dtypes()根据列的数据类型（dtype）过滤列
    # include：白名单模式，只保留属于指定类型的列
    numeric_columns = df.select_dtypes(include="number").columns.tolist()
    # include：白名单模式，只保留属于指定类型的列
    categorical_columns = df.select_dtypes(exclude="number").columns.tolist()

    numeric_summary = {}
    if numeric_columns:
        numeric_summary = df[numeric_columns].describe().to_dict()

    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "columns": df.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "missing_values": df.isnull().sum().to_dict(),
        "numeric_summary": numeric_summary,
    }
    
# load_dataset：读取 CSV
def load_dataset(dataset_id: str) -> pd.DataFrame:
    path = get_dataset_path(dataset_id) 
    
    try:
        return pd.read_csv(path)
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"读取数据集失败: {exc}",
        )
        

# save_uploaded_dataset：保存上传文件并返回 dataset_id
async def save_uploaded_dataset(file: UploadFile) -> dict:
    if file.filename is None or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="仅支持CSV文件上传",
        )
        
    dataset_id = uuid4().hex
    save_path = DATA_DIR/f"{dataset_id}.csv"
    
    content = await file.read()
    if not content:
        raise HTTPException(
            status_code=400,
            detail="上传的文件为空",
        )
    save_path.write_bytes(content)
    
    try:
        df = pd.read_csv(save_path)
    except Exception as exc:
        # 文件存在 → 删除；文件不存在 → 啥也不做，无报错
        save_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code= 400,
            detail= f"CSV 文件读取失败：{exc}"
        )
        
    if df.empty:
        # 删除空文件 missing_ok=True,开启 “文件不存在也不报错” 模式
        save_path.unlink(missing_ok=True)
        raise HTTPException(
            status_code=400,
            detail="上传的 CSV 文件为空",
        )
    
    preview = df.head(5).to_dict(orient="records")
    profile = profile_dataframe(df)
    
    return {
            "dataset_id": dataset_id,
            "filename": file.filename,
            "content_type": file.content_type,
            "profile": profile,
            "preview": preview,
        }
    
# get_dataset_profile：根据 dataset_id 返回 profile
def get_dataset_profile(dataset_id: str) -> dict:
    df = load_dataset(dataset_id)
    profile = profile_dataframe(df)

    return {
        "dataset_id": dataset_id,
        "profile": profile,
    }
    
    