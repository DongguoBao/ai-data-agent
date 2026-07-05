# 数据分析demo
这是一个简单基于 FastAPI、pandas的数据分析 API学习项目，最终的目的是做一个数据分析 Agent 系统

当前支持上传 CSV，并返回数据集基础画像。后续会接入 SQL 查询、LLM 和 Agent 能力。

## 当前功能：
- 上传 CSV 文件
- 保存上传后的 CSV 文件
- 为上传数据生成 dataset_id
- 根据 dataset_id 查询数据集 profile
- 返回行数、列数、字段名、字段类型
- 返回数值列和类别列
- 返回缺失值统计
- 返回数值列描述统计
- 返回前 5 行数据预览

## 项目结构为：
ai-data-agent/
  app/
    __init__.py
    main.py
    schemas/
      __init__.py
      dataset.py
    services/
      __init__.py
      data_service.py
  data/
  README.md
  pyproject.toml
  uv.lock

* main.py：接口入口
* schemas/：请求体模型
* services/：业务逻辑
* data/：保存上传文件
* README.md：项目说明
* pyproject.toml：项目配置和依赖
* uv.lock：依赖锁定文件

虚拟环境安装：uv sync
启动命令：
- 在项目根目录(\ai-data-agent)执行 uv run uvicorn app.main:app --reload
启动成功后，终端会显示类似：Uvicorn running on http://127.0.0.1:8000
打开接口文档：http://127.0.0.1:8000/docs

现在的核心接口有：
* GET /health
* GET /version
* POST /echo
* GET /search
* GET /datasets/{dataset_id}
* POST /ask
* POST /datasets/upload
* GET /datasets/{dataset_id}/profile

测试流程：
1. 启动服务
2. 打开 /docs
3. 上传 CSV
4. 复制返回的 dataset_id
5. 调用 /datasets/{dataset_id}/profile
6. 查看 profile 返回结果
