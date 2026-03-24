#coding:utf-8

import argparse

import networkx as nx
from pyvis.network import Network


def buildSubgraph(graph: nx.Graph) -> nx.Graph:
  keepTypes = {"entity", "event"}
  keepNodes = [
    node
    for node, data in graph.nodes(data=True)
    if data.get("type") in keepTypes
  ]
  return graph.subgraph(keepNodes).copy()


def getNodeLabel(node: str, data: dict, maxLabelLength: int) -> str:
  label = str(data.get("id", node)).strip()
  if len(label) > maxLabelLength:
    return label[: maxLabelLength - 3] + "..."
  return label


def addNodes(net: Network, graph: nx.Graph, maxLabelLength: int) -> None:
  colorMap = {
    "entity": "#2E86AB",
    "event": "#F18F01",
  }

  for node, data in graph.nodes(data=True):
    nodeType = data.get("type", "unknown")
    label = getNodeLabel(node, data, maxLabelLength)
    titleParts = [
      f"name: {data.get('id', node)}",
      f"type: {nodeType}",
    ]

    if data.get("file_id"):
      titleParts.append(f"file_id: {data['file_id']}")

    net.add_node(
      node,
      label=label,
      title="<br>".join(titleParts),
      color=colorMap.get(nodeType, "#999999"),
      size=20 if nodeType == "entity" else 14,
    )


def addEdges(net: Network, graph: nx.Graph) -> None:
  for source, target, data in graph.edges(data=True):
    relation = str(data.get("relation", "")).strip()
    edgeType = str(data.get("type", "")).strip()
    titleParts = []

    if relation:
      titleParts.append(f"relation: {relation}")
    if edgeType:
      titleParts.append(f"type: {edgeType}")

    net.add_edge(
      source,
      target,
      label=relation,
      title="<br>".join(titleParts),
    )


def configureNetwork(net: Network) -> None:
  net.set_options("""
  const options = {
    "physics": {
      "enabled": true,
      "forceAtlas2Based": {
        "gravitationalConstant": -80,
        "centralGravity": 0.01,
        "springLength": 120,
        "springConstant": 0.08
      },
      "solver": "forceAtlas2Based",
      "stabilization": {
        "enabled": true,
        "iterations": 150
      }
    },
    "nodes": {
      "shape": "dot",
      "font": {
        "size": 16
      }
    },
    "edges": {
      "arrows": {
        "to": {
          "enabled": true
        }
      },
      "smooth": false,
      "font": {
        "size": 10,
        "align": "middle"
      }
    },
    "interaction": {
      "hover": true,
      "navigationButtons": true,
      "keyboard": true
    }
  }
  """)


def visualizeEntityEventGraph(graphPath: str, outputPath: str, maxLabelLength: int) -> None:
  graph = nx.read_graphml(graphPath)
  subgraph = buildSubgraph(graph)

  net = Network(
    height="900px",
    width="100%",
    directed=True,
    bgcolor="#FFFFFF",
    font_color="#222222",
  )

  addNodes(net, subgraph, maxLabelLength)
  addEdges(net, subgraph)
  configureNetwork(net)
  net.write_html(outputPath, notebook=False, open_browser=False)

  print(f"Generated: {outputPath}")
  print(f"Nodes: {subgraph.number_of_nodes()}")
  print(f"Edges: {subgraph.number_of_edges()}")


def parseArgs() -> argparse.Namespace:
  parser = argparse.ArgumentParser(
    description="Visualize entity and event nodes from a GraphML knowledge graph."
  )
  parser.add_argument(
    "--graph-path",
    default="import/Dulce/kg_graphml/Dulce_graph.graphml",
    help="Path to the input GraphML file.",
  )
  parser.add_argument(
    "--output-path",
    default="dulce_entity_event.html",
    help="Path to the output HTML file.",
  )
  parser.add_argument(
    "--max-label-length",
    type=int,
    default=60,
    help="Maximum label length before truncation.",
  )
  return parser.parse_args()


if __name__ == "__main__":
  args = parseArgs()
  visualizeEntityEventGraph(
    graphPath=args.graph_path,
    outputPath=args.output_path,
    maxLabelLength=args.max_label_length,
  )
