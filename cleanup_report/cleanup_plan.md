# AutoSchemaKG 精简清理计划

## 目标
- 保留 `atlas_rag` 核心包及正式评测/托管相关代码
- 删除版本历史、编译产物、生成结果、示例大文件与上游 vendored 仓库中的非运行资源
- 不直接修改原仓库，改为生成新的精简目录 `../AutoSchemaKG_minimal`

## 主流程识别
1. KG 构建主流程：`atlas_rag/kg_construction/triple_extraction.py` + `atlas_rag/llm_generator/`
2. 检索/索引主流程：`atlas_rag/vectorstore/` + `atlas_rag/retriever/`
3. Neo4j API 托管：`atlas_rag/kg_construction/neo4j/neo4j_api.py`
4. 评测能力：`atlas_rag/evaluation/`、`EvaluateKGC/`、`EvaluateFactuality/`、`EvaluateGeneralTask/`

## 清理策略
- 对明显冗余内容直接不复制到新目录
- 对仍可能有价值但依赖外部资源的脚本先保留，并在报告中标记为“待验证”
- 对移除的大型数据目录提供 README 占位说明，避免后续使用时无从判断
