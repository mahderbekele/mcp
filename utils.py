def print_results(results):
    """Nicely format and print vector search results."""
    for idx, item in enumerate(results.data, 1):
        print(f"{idx}. Score: {item.score:.4f}")
        print(f"   Text: {item.text[:200]}...\n")

