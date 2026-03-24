#coding:utf-8

import argparse
import os
import sys
from pathlib import Path

from openai import OpenAI

from atlas_rag.kg_construction.triple_config import ProcessingConfig
from atlas_rag.kg_construction.triple_extraction import KnowledgeGraphExtractor
from atlas_rag.llm_generator import LLMGenerator


def parseArgs() -> argparse.Namespace:
  parser = argparse.ArgumentParser(
    description="Run a minimal AutoSchemaKG demo with the bundled Dulce sample."
  )
  parser.add_argument(
    "--base-url",
    default=os.getenv("OPENAI_BASE_URL"),
    help="OpenAI-compatible API base URL. Defaults to OPENAI_BASE_URL.",
  )
  parser.add_argument(
    "--api-key",
    default=os.getenv("OPENAI_API_KEY"),
    help="API key for the OpenAI-compatible API. Defaults to OPENAI_API_KEY.",
  )
  parser.add_argument(
    "--model",
    default=os.getenv("MODEL_NAME"),
    help="Model name. Defaults to MODEL_NAME.",
  )
  parser.add_argument(
    "--input-file",
    default="example/example_data/Dulce.json",
    help="Input JSON file for the demo.",
  )
  parser.add_argument(
    "--keyword",
    default=None,
    help="Filename pattern used for output naming. Defaults to the input filename stem.",
  )
  parser.add_argument(
    "--output-dir",
    default="import/Dulce_demo",
    help="Output directory for generated artifacts.",
  )
  parser.add_argument(
    "--html-path",
    default="dulce_demo.html",
    help="Output HTML path for the visualization.",
  )
  parser.add_argument(
    "--batch-size-triple",
    type=int,
    default=2,
    help="Batch size for triple extraction.",
  )
  parser.add_argument(
    "--batch-size-concept",
    type=int,
    default=8,
    help="Batch size for concept generation.",
  )
  parser.add_argument(
    "--max-new-tokens",
    type=int,
    default=2048,
    help="Maximum generated tokens per request.",
  )
  parser.add_argument(
    "--max-workers",
    type=int,
    default=2,
    help="Maximum concurrent API workers.",
  )
  parser.add_argument(
    "--skip-visualize",
    action="store_true",
    help="Skip HTML visualization generation.",
  )
  return parser.parse_args()


def validateArgs(args: argparse.Namespace) -> tuple[Path, str, Path, Path]:
  if not args.base_url:
    raise ValueError("Missing --base-url or OPENAI_BASE_URL.")
  if not args.api_key:
    raise ValueError("Missing --api-key or OPENAI_API_KEY.")
  if not args.model:
    raise ValueError("Missing --model or MODEL_NAME.")

  inputFile = Path(args.input_file).expanduser().resolve()
  if not inputFile.is_file():
    raise FileNotFoundError(f"Input file not found: {inputFile}")

  keyword = args.keyword or inputFile.stem
  outputDir = Path(args.output_dir).expanduser().resolve()
  htmlPath = Path(args.html_path).expanduser().resolve()
  return inputFile, keyword, outputDir, htmlPath


def runPipeline(args: argparse.Namespace, inputFile: Path, keyword: str, outputDir: Path) -> Path:
  outputDir.mkdir(parents=True, exist_ok=True)

  client = OpenAI(base_url=args.base_url, api_key=args.api_key)
  generator = LLMGenerator(
    client=client,
    model_name=args.model,
    max_workers=args.max_workers,
  )
  config = ProcessingConfig(
    model_path=args.model,
    data_directory=str(inputFile.parent),
    filename_pattern=keyword,
    batch_size_triple=args.batch_size_triple,
    batch_size_concept=args.batch_size_concept,
    output_directory=str(outputDir),
    max_new_tokens=args.max_new_tokens,
    max_workers=args.max_workers,
    remove_doc_spaces=True,
  )
  extractor = KnowledgeGraphExtractor(model=generator, config=config)

  print(f"[1/5] Running triple extraction on {inputFile}")
  extractor.run_extraction()

  print("[2/5] Converting extraction JSON to CSV")
  extractor.convert_json_to_csv()

  print("[3/5] Generating concept CSV")
  extractor.generate_concept_csv_temp(batch_size=args.batch_size_concept)

  print("[4/5] Merging concept CSV")
  extractor.create_concept_csv()

  print("[5/5] Exporting GraphML")
  extractor.convert_to_graphml()

  return outputDir / "kg_graphml" / f"{keyword}_graph.graphml"


def maybeVisualize(graphPath: Path, htmlPath: Path, skipVisualize: bool) -> None:
  if skipVisualize:
    print("Visualization skipped.")
    return

  try:
    from visualize_entity_event import visualizeEntityEventGraph
  except ImportError as exc:
    print(f"Skip visualization because an optional dependency is missing: {exc}")
    return

  if not graphPath.is_file():
    raise FileNotFoundError(f"GraphML file not found: {graphPath}")

  print(f"Generating HTML visualization: {htmlPath}")
  visualizeEntityEventGraph(
    graphPath=str(graphPath),
    outputPath=str(htmlPath),
    maxLabelLength=60,
  )


def main() -> int:
  args = parseArgs()

  try:
    inputFile, keyword, outputDir, htmlPath = validateArgs(args)
    graphPath = runPipeline(args, inputFile, keyword, outputDir)
    maybeVisualize(graphPath, htmlPath, args.skip_visualize)
  except Exception as exc:
    print(f"Demo failed: {exc}", file=sys.stderr)
    return 1

  print("Demo completed.")
  print(f"Output directory: {outputDir}")
  print(f"GraphML: {graphPath}")
  if not args.skip_visualize:
    print(f"HTML: {htmlPath}")
  return 0


if __name__ == "__main__":
  raise SystemExit(main())
