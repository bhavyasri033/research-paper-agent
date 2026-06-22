import json

with open(
    "data/raw/graph_neural_networks.json",
    "r",
    encoding="utf-8"
) as f:

    papers = json.load(f)

for i, paper in enumerate(papers[:10]):

    print("\n" + "=" * 100)

    print(
        f"\nPAPER {i+1}"
    )

    print(
        "\nTITLE:\n"
    )

    print(
        paper.get("title")
    )

    print(
        "\nABSTRACT:\n"
    )

    print(
        paper.get("abstract")
    )

    print("\n")