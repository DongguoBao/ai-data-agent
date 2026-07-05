import duckdb
import pandas as pd
import math
from fastapi import HTTPException

def clean_value(value):
    # 如果值是 NaN 或 None，则返回 None
    if pd.isna(value):
        return None
    
    # 如果值是 numpy 的标量类型（如 numpy.int64、numpy.float64 等），则使用 item() 方法转换为 Python 原生类型
    if hasattr(value, 'item'):
        return value.item()
    
    # 如果值是无穷大或无穷小，则返回 None
    if isinstance(value, (int, float)) and math.isinf(value):
        return None

    return value

def query_dataframe(df: pd.DataFrame, sql: str) -> dict:
    if not sql or not sql.strip():
        raise HTTPException(
            status_code=400,
            detail="SQL 查询不能为空",
        )
    
    conn = None
    
    try:
        # 1. 创建 DuckDB 连接
        conn = duckdb.connect()
        # 2. 把 DataFrame 注册成 data 表
        conn.register('data', df)
        # 3. 执行用户传入的 SQL
        # 4. 查询结果转成 DataFrame
        result_df = conn.execute(sql).fetchdf()
    # 6. SQL 错误时返回 400
    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"SQL 查询失败: {exc}",
        )
    finally:
        if conn is not None:
            conn.close()
            
    rows = [ [clean_value(value) for value in row]
            for row in result_df.values.tolist()
            ]
    
    # 5. 返回 columns 和 rows
    return {
        "columns": result_df.columns.tolist(),
        "rows": rows,
        "row_count": len(rows),
    }