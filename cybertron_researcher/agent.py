import datetime
from typing import Dict, Any, Optional
from .search import WebSearcher
from .extractor import KnowledgeExtractor
from .vault import VaultClient
from .config import settings


class ResearchAgent:
    """Autonomous Research Agent pipeline orchestrator."""

    def __init__(
        self,
        searcher: Optional[WebSearcher] = None,
        extractor: Optional[KnowledgeExtractor] = None,
        vault_client: Optional[VaultClient] = None
    ):
        self.searcher = searcher or WebSearcher()
        self.extractor = extractor or KnowledgeExtractor()
        self.vault_client = vault_client or VaultClient()

    def run(
        self,
        topic: str,
        depth: int = 3,
        target_dir: str = "wiki",
        mode: str = "auto"
    ) -> Dict[str, Any]:
        """Execute full research and vault extraction pipeline."""
        start_time = datetime.datetime.now()

        # Step 1: Web Search Discovery
        search_results = self.searcher.search(query=topic, max_results=depth)

        # Step 2: Knowledge Synthesis & Markdown formatting
        extraction = self.extractor.synthesize(topic=topic, search_results=search_results)

        # Step 3: Vault Publication Path Determination
        filename = f"{extraction.slug}.md"
        relative_path = f"{target_dir.strip('/')}/{filename}"

        # Step 4: Write to Second Brain Vault
        write_result = self.vault_client.write_note(
            relative_path=relative_path,
            content=extraction.markdown_note,
            tags=extraction.tags,
            mode=mode
        )

        elapsed = (datetime.datetime.now() - start_time).total_seconds()

        return {
            "status": "success" if write_result.get("success") else "failed",
            "topic": topic,
            "slug": extraction.slug,
            "relative_path": relative_path,
            "sources_crawled": len(search_results),
            "concepts_extracted": extraction.concepts,
            "key_takeaways": extraction.key_takeaways,
            "vault_write": write_result,
            "elapsed_seconds": elapsed
        }
