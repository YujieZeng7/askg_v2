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

## 一键 Demo
- 根目录提供了 `run_demo.py`，会直接使用仓库内置的 `example/example_data/Dulce.json` 跑通最小 KG 构建流程，并额外生成 GraphML 可视化 HTML。
- 先启动一个 OpenAI 兼容接口，例如本地 `vllm`：`vllm serve Qwen/Qwen2.5-7B-Instruct --port 8135 --max-model-len 8192`
- 然后执行：

```bash
python run_demo.py \
  --base-url http://xxxxxxxxx/v1 \
  --api-key EMPTY \
  --model Qwen/Qwen2.5-7B-Instruct
```

- 也可以改用环境变量：

```bash
export OPENAI_BASE_URL=http://xxxxxxxxx/v1
export OPENAI_API_KEY=EMPTY
export MODEL_NAME=Qwen/Qwen2.5-7B-Instruct
python run_demo.py
```

- 默认输出：
  - 图谱产物：`import/Dulce_demo/`
  - GraphML：`import/Dulce_demo/kg_graphml/Dulce_graph.graphml`
  - HTML 可视化：`dulce_demo.html`
- 查看参数：`python run_demo.py --help`

## 不再内置的数据
- `EvaluateKGC/SchemaQuality/data/`
- `example/example_scripts/custom_extraction/custom_benchmark/qa_data/`
- 示例 PDF 原文件

如需恢复这些能力，请按 README_ORI.md 中的公开链接或说明重新下载。
