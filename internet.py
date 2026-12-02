
from ddgs import DDGS


def search_internet(query):

    results = DDGS().text(
        query,
        region="br-pt",
        safesearch="on",
        max_results=5
    )

    if not results:
        raise RuntimeError(
            "Nenhum resultado encontrado."
        )

    sources = []

    for number, result in enumerate(results, 1):

        title = result.get("title", "")
        link = result.get("href", "")
        description = result.get("body", "")

        sources.append(
            f"[{number}] {title}\n"
            f"{description}\n"
            f"Fonte: {link}"
        )

    return "\n\n".join(sources)
