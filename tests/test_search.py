from cybertron_researcher.search import WebSearcher


def test_search_fallback():
    searcher = WebSearcher()
    # Test query execution
    results = searcher.search("Cybertron Architecture Test", max_results=2)
    assert isinstance(results, list)
    assert len(results) > 0
    assert "title" in results[0]
    assert "url" in results[0]
