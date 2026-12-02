from cybertron_researcher.extractor import KnowledgeExtractor


def test_fallback_synthesis():
    extractor = KnowledgeExtractor(api_key=None)
    mock_search = [
        {"title": "Test Source", "url": "https://example.com/test", "snippet": "Sample snippet for testing"}
    ]
    extraction = extractor.synthesize("Quantum Agentic Workflows", mock_search)
    assert extraction.title == "Quantum Agentic Workflows"
    assert extraction.slug == "quantum-agentic-workflows"
    assert "Quantum Agentic Workflows" in extraction.markdown_note
    assert "author: \"TARS / Cybertron Research Agent\"" in extraction.markdown_note
