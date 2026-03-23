# 删除建议清单

| 路径 | 大小 | 分类 | 理由 | 风险 |
|---|---:|---|---|---|
| `.git` | 113M | 可以删除 | 仅包含版本历史，不属于迁移后的最小可运行代码集 | 低 |
| `docs/` | 27M | 可以删除 | Sphinx 文档与构建产物，不影响主流程运行 | 低 |
| `dist/` | 3.7M | 可以删除 | 已构建的 wheel/tar.gz，可重新打包生成 | 低 |
| `tests/` | 64K | 可以删除 | 测试不属于交付主流程；且部分测试路径已与当前代码结构不一致 | 中 |
| `__pycache__/` | 12K | 可以删除 | Python 缓存文件 | 低 |
| `lib/` | 756K | 可以删除 | 前端静态库，仅用于已生成 HTML 可视化产物 | 低 |
| `dulce_entity_event.html` | 220K | 可以删除 | 已生成的可视化 HTML，不是源码 | 低 |
| `import/` | 1.7M | 可以删除 | 示例运行产物，可由主流程重新生成 | 低 |
| `run_test.py` | 35 lines | 可以删除 | 本地环境专用演示脚本，硬编码了私有接口地址 | 低 |
| `test_deepseek.py` | 39 lines | 可以删除 | 本地连通性测试脚本，不属于核心功能 | 低 |
| `check_toml.py` | 11 lines | 可以删除 | 一次性辅助检查脚本 | 低 |
| `example/generated/` | 2.2M | 可以删除 | 示例生成结果，不是源码 | 低 |
| `example/*.ipynb` | notebooks | 可以删除 | 演示型 notebook，可由 README 和脚本替代 | 低 |
| `example/example_data/pdf_data/*.pdf` | 30M | 可以删除 | 大体积示例原始 PDF，不影响核心包功能 | 低 |
| `example/example_scripts/custom_extraction/custom_benchmark/qa_data/` | 26M | 可以删除 | 基准问答数据为示例资源，可外部下载 | 中 |
| `EvaluateKGC/SchemaQuality/data/` | 269M | 可以删除 | 评测数据集体积最大，但评测代码可保留并通过外部下载恢复 | 中 |
| `EvaluateGeneralTask/lm-evaluation-harness/tests/` | test assets | 可以删除 | 上游 harness 测试资源，不影响运行 MMLU 评测 | 低 |
| `EvaluateGeneralTask/lm-evaluation-harness/docs/` | docs | 可以删除 | 上游说明文档，不影响运行 | 低 |
| `EvaluateGeneralTask/lm-evaluation-harness/examples/` | examples | 可以删除 | 上游示例，不影响运行 | 低 |
| `atlas_rag/` | 960K | 必须保留 | 核心源码包，包含 KG 构建、检索、索引和评测主逻辑 | 高 |
| `pyproject.toml` | 57 lines | 必须保留 | 安装与依赖声明入口 | 高 |
| `README.md` | 225 lines | 必须保留 | 项目主说明与公开用法入口 | 中 |
| `neo4j_scripts/` | 72K | 待验证 | 用于 Neo4j 部署与下载，非所有场景必需，但保留可避免托管功能缺失 | 中 |
| `EvaluateKGC/` | code kept, data externalized | 待验证 | 评测代码属于正式功能，但数据可外置 | 中 |
| `EvaluateGeneralTask/lm-evaluation-harness/` | slim vendor kept | 待验证 | MMLU 评测依赖该目录，已删除其非运行资源 | 中 |
| `atlas_mutihopqa.py` | 97 lines | 待验证 | 多跳 QA 入口脚本依赖外部 benchmark_data、config.ini 和 GPU | 高 |
| `visualize_entity_event.py` | 164 lines | 待验证 | 可视化工具依赖 pyvis，非核心推理链路但可能被使用 | 中 |
| `example/example_scripts/neo4j_kg/` | 32K | 待验证 | 示例脚本含硬编码路径，但保留以避免托管示例缺失 | 中 |
