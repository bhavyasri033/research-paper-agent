import requests


class OpenAlexCollector:

    BASE_URL = "https://api.openalex.org/works"

    def reconstruct_abstract(self, abstract_index):
        """
        Convert OpenAlex abstract_inverted_index
        back into normal text.
        """

        if not abstract_index:
            return ""

        words = []

        for word, positions in abstract_index.items():
            for pos in positions:
                words.append((pos, word))

        words.sort(key=lambda x: x[0])

        return " ".join(
            word for _, word in words
        )

    def extract_metadata(self, paper):
        """
        Safely extract metadata from a paper.
        """

        # ---------- Authors ----------

        authors = []

        for authorship in (
            paper.get("authorships") or []
        ):

            author = (
                authorship.get("author")
                or {}
            )

            author_name = author.get(
                "display_name"
            )

            if author_name:
                authors.append(author_name)

        # ---------- Concepts ----------

        concepts = []

        for concept in (
            paper.get("concepts") or []
        ):

            concept_name = concept.get(
                "display_name"
            )

            if concept_name:
                concepts.append(concept_name)

        # ---------- Source ----------

        primary_location = (
            paper.get("primary_location")
            or {}
        )

        source = (
            primary_location.get("source")
            or {}
        )

        source_name = source.get(
            "display_name"
        )

        # ---------- Metadata ----------

        metadata = {

            "paper_id":
            paper.get("id"),

            "title":
            paper.get("title"),

            "abstract":
            self.reconstruct_abstract(
                paper.get(
                    "abstract_inverted_index"
                )
            ),

            "publication_year":
            paper.get(
                "publication_year"
            ),

            "citation_count":
            paper.get(
                "cited_by_count",
                0
            ),

            "authors":
            authors,

            "concepts":
            concepts,

            "doi":
            paper.get("doi"),

            "referenced_works":
            paper.get(
                "referenced_works"
            )
            or [],

            "source":
            source_name,

            "openalex_url":
            paper.get("id")
        }

        return metadata

    def collect_domain(
        self,
        domain,
        max_papers=100
    ):

        papers = []

        per_page = 50

        total_pages = (
            max_papers + per_page - 1
        ) // per_page

        for page in range(
            1,
            total_pages + 1
        ):

            print(
                f"Fetching page {page}..."
            )

            params = {

                "search":
                domain,

                "page":
                page,

                "per-page":
                per_page
            }

            try:

                response = requests.get(
                    self.BASE_URL,
                    params=params,
                    timeout=30
                )

                response.raise_for_status()

                data = response.json()

                results = data.get(
                    "results",
                    []
                )

                if not results:

                    print(
                        "No more papers found."
                    )

                    break

                for paper in results:

                    try:

                        metadata = (
                            self.extract_metadata(
                                paper
                            )
                        )

                        papers.append(
                            metadata
                        )

                    except Exception as e:

                        print(
                            f"Skipping paper: {e}"
                        )

                        continue

            except Exception as e:

                print(
                    f"Request failed: {e}"
                )

                continue

        return papers[:max_papers]