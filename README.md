## 运行前需要明确的外部依赖
- Python >= 3.9
- `torch`、`faiss-cpu`/`faiss-gpu`、`pyvis` 未在根 `pyproject.toml` 中完整声明，按实际场景补装
- LLM 调用需要 OpenAI 兼容接口或 HuggingFace/transformers 模型
- Neo4j 托管功能需要本地或远程 Neo4j + Graph Data Science
- 多跳 QA 与部分评测依赖外部 benchmark 数据、模型 API key、GPU

## 推荐的最小运行方式
1. 安装基础依赖：`pip install -e .`
2. 根据使用场景补装：
   - 向量索引：`pip install faiss-cpu`
   - 本地推理：`pip install torch`
   - 可视化：`pip install pyvis`
3. 准备 OpenAI 兼容服务或本地模型
4. 用 `example/example_data/Dulce.json` 作为输入，参考根 `README.md` 的 KG 构建流程执行

## 不再内置的数据
- `EvaluateKGC/SchemaQuality/data/`
- `example/example_scripts/custom_extraction/custom_benchmark/qa_data/`
- 示例 PDF 原文件

如需恢复这些能力，请按 README_ORI.md 中的公开链接或说明重新下载。
