import json
import os

from openalex_collector import OpenAlexCollector

collector = OpenAlexCollector()

domains = [

    "Graph Neural Networks",

    "Knowledge Graphs",

    "Agentic AI",

    "Retrieval Augmented Generation"
]

os.makedirs(
    "data/raw",
    exist_ok=True
)

for domain in domains:

    print(
        f"\nCollecting papers for: {domain}"
    )

    papers = collector.collect_domain(
        domain=domain,
        max_papers=100
    )

    filename = (
        domain.lower()
        .replace(" ", "_")
    )

    output_path = (
        f"data/raw/{filename}.json"
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            papers,
            f,
            indent=4,
            ensure_ascii=False
        )

    print(
        f"Saved {len(papers)} papers to {output_path}"
    )

print("\nCollection Complete.")