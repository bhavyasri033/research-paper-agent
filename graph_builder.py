import os
import json
import networkx as nx

all_papers = []

folder = "data/raw"

for file_name in os.listdir(folder):

    if file_name.endswith(".json"):

        file_path = os.path.join(
            folder,
            file_name
        )

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:

            papers = json.load(f)

            all_papers.extend(
                papers
            )

print(
    f"Total Papers Loaded: {len(all_papers)}"
)

# Create Graph
G = nx.Graph()

# Paper Nodes
for paper in all_papers:

    paper_id = paper.get("paper_id")

    if not paper_id:
        continue

    G.add_node(
        paper_id,
        node_type="paper"
    )

# Author Nodes
for paper in all_papers:

    paper_id = paper.get("paper_id")

    if not paper_id:
        continue

    for author in paper.get(
        "authors",
        []
    ):

        G.add_node(
            author,
            node_type="author"
        )

        G.add_edge(
            paper_id,
            author,
            relation="WRITTEN_BY"
        )

# Concept Nodes
for paper in all_papers:

    paper_id = paper.get("paper_id")

    if not paper_id:
        continue

    for concept in paper.get(
        "concepts",
        []
    ):

        G.add_node(
            concept,
            node_type="concept"
        )

        G.add_edge(
            paper_id,
            concept,
            relation="HAS_CONCEPT"
        )

print("\nGraph Statistics")

print(
    "Nodes:",
    G.number_of_nodes()
)

print(
    "Edges:",
    G.number_of_edges()
)

import matplotlib.pyplot as plt

# ---------------------------
# Pick one paper
# ---------------------------

paper_node = None

for node, data in G.nodes(data=True):

    if data.get("node_type") == "paper":
        paper_node = node
        break

# ---------------------------
# Get neighbors
# ---------------------------

neighbors = list(
    G.neighbors(paper_node)
)

nodes_to_draw = [paper_node]

nodes_to_draw.extend(
    neighbors
)

H = G.subgraph(
    nodes_to_draw
)

print(
    "Visualization Nodes:",
    H.number_of_nodes()
)

print(
    "Visualization Edges:",
    H.number_of_edges()
)

# ---------------------------
# Draw
# ---------------------------

plt.figure(figsize=(12,8))

pos = nx.spring_layout(
    H,
    seed=42
)

colors = []

for node in H.nodes():

    node_type = H.nodes[node].get(
        "node_type"
    )

    if node_type == "paper":
        colors.append("red")

    elif node_type == "author":
        colors.append("blue")

    elif node_type == "concept":
        colors.append("green")

    else:
        colors.append("gray")

nx.draw(
    H,
    pos,
    node_color=colors,
    with_labels=False,
    node_size=300
)

plt.title(
    "Single Paper Neighborhood"
)

plt.show()

paper_count = 0
author_count = 0
concept_count = 0

for node, data in G.nodes(data=True):

    node_type = data.get(
        "node_type"
    )

    if node_type == "paper":
        paper_count += 1

    elif node_type == "author":
        author_count += 1

    elif node_type == "concept":
        concept_count += 1

print("\nNode Breakdown")

print("Papers:", paper_count)
print("Authors:", author_count)
print("Concepts:", concept_count)
