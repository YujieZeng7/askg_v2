# 体积分析

## 原仓库最大项
- `EvaluateKGC/SchemaQuality/data/`：约 `269M`
- `.git/`：约 `113M`
- `example/`：约 `60M`
- `docs/`：约 `27M`
- `dist/`：约 `3.7M`

## 精简后最大项
- `EvaluateGeneralTask/`：约 `1.3M`
- `example/`：约 `1.2M`
- `atlas_rag/`：约 `584K`
- `EvaluateKGC/`：约 `100K`
- `neo4j_scripts/`：约 `72K`

## 判断依据
- 最大体积主要来自数据集、Git 历史、示例大文件和文档构建产物，而不是核心源码
- `atlas_rag/` 本身不足 `1M`，说明核心代码并不臃肿
