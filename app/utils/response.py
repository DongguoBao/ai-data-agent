from fastapi import HTTPException,Request
from fastapi.responses import JSONResponse

'''
success_response：统一成功返回
error_response：统一失败返回
http_exception_handler：处理你主动抛出的 HTTPException
general_exception_handler：处理没预料到的系统异常
'''

# 定义统一的成功响应格式
def success_response(data=None,message:str=""):
    return {
        "success": True,
        "data": data,
        "message": message,
    }

# 定义统一的错误响应格式  
def error_response(message:str,data=None):
    return {
        "success": False,
        "data": data,
        "message": message,
    }

# 定义全局异常处理器，捕获 HTTPException 并返回统一的错误响应格式
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=error_response(message=str(exc.detail)),
    )

# 定义全局异常处理器，捕获所有未处理的异常并返回统一的错误响应格式
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content=error_response(message="服务器内部错误"),
    )