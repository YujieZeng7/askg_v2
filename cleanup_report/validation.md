# 运行验证

## 已完成验证
- `python -m compileall atlas_rag EvaluateKGC EvaluateFactuality EvaluateGeneralTask example neo4j_scripts atlas_mutihopqa.py visualize_entity_event.py` 通过
- `python -m pip wheel . --no-deps -w /tmp/autoschemakg_minimal_wheel` 成功，说明根包仍可构建
- `from atlas_rag.kg_construction.triple_config import ProcessingConfig` 导入成功
- `from atlas_rag.vectorstore.create_graph_index import create_embeddings_and_index` 导入成功

## 暂未完成的动态验证
- 未执行真实 LLM 抽取流程：需要可用模型或 OpenAI 兼容接口
- 未执行 Neo4j API 启动：当前环境缺少 `neo4j` Python 包，且需要 Neo4j/Graph Data Science 服务
- 未执行多跳 QA 与完整评测：依赖 GPU、外部 benchmark 数据和 API key

## 静态验证结论
- 精简操作没有破坏 Python 语法和打包结构
- 主包安装/构建链路保留
- 涉及外部服务和大数据资源的能力已保留代码入口，但运行前需补齐环境
