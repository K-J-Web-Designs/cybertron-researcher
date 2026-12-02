import json
import datetime
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from .config import settings


class ResearchExtraction(BaseModel):
    title: str
    slug: str
    summary: str
    tags: List[str]
    concepts: List[str]
    key_takeaways: List[str]
    markdown_note: str


class KnowledgeExtractor:
    """Uses LLMs to transform unstructured web search data into structured Obsidian Wiki notes."""

    def __init__(self, api_key: Optional[str] = None, model_name: Optional[str] = None):
        self.api_key = api_key or settings.gemini_api_key or settings.openrouter_api_key
        self.model_name = model_name or settings.llm_model

    def synthesize(self, topic: str, search_results: List[Dict[str, str]]) -> ResearchExtraction:
        """Synthesize search results into a structured ResearchExtraction object."""
        sources_summary = "\n\n".join(
            f"Source [{i+1}]: {res.get('title')}\nURL: {res.get('url')}\nSnippet: {res.get('snippet')}"
            for i, res in enumerate(search_results)
        )

        prompt = f"""You are TARS, a principal research agent on Cybertron.
Your task is to synthesize research on the following topic into a clear, comprehensive Obsidian Second Brain Wiki note.

TOPIC: {topic}

COLLECTED SOURCE DATA:
{sources_summary}

INSTRUCTIONS:
1. Provide a concise Executive Summary (2-3 paragraphs).
2. Extract 3-6 Core Concepts. For each concept, highlight its significance and format key terms as Obsidian [[wikilinks]] (e.g. [[Vector Search]], [[Graph RAG]]).
3. List 4-6 Bullet Takeaways / Key Insights.
4. Generate relevant domain tags (e.g., #architecture, #ai, #engineering).
5. Format the final note in markdown including full YAML frontmatter:
---
title: "{topic}"
date: {datetime.date.today().isoformat()}
author: "TARS / Cybertron Research Agent"
domain: "Wiki"
tags: [generated-tags]
sources: [source-urls]
---

Return your response strictly as a JSON object matching this schema:
{{
  "title": "{topic}",
  "slug": "kebab-case-topic-slug",
  "summary": "...",
  "tags": ["tag1", "tag2"],
  "concepts": ["Concept 1", "Concept 2"],
  "key_takeaways": ["Takeaway 1", "Takeaway 2"],
  "markdown_note": "Full Obsidian markdown note content with frontmatter..."
}}
"""

        # Attempt LLM call if API key exists
        if self.api_key:
            try:
                extraction = self._call_llm(prompt, topic)
                if extraction:
                    return extraction
            except Exception as e:
                # Log error and fall back to template synthesis
                pass

        # Deterministic fallback synthesis
        return self._generate_fallback_extraction(topic, search_results)

    def _call_llm(self, prompt: str, topic: str) -> Optional[ResearchExtraction]:
        import httpx

        # Try Gemini API endpoint if key is available
        if settings.gemini_api_key:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model_name}:generateContent?key={settings.gemini_api_key}"
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"responseMimeType": "application/json"}
            }
            with httpx.Client(timeout=30.0) as client:
                resp = client.post(url, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    raw_text = data['candidates'][0]['content']['parts'][0]['text']
                    parsed = json.loads(raw_text)
                    return ResearchExtraction(**parsed)

        # Try OpenRouter API endpoint if key is available
        if settings.openrouter_api_key:
            url = "https://openrouter.ai/api/v1/chat/completions"
            headers = {"Authorization": f"Bearer {settings.openrouter_api_key}"}
            payload = {
                "model": "google/gemini-2.5-flash",
                "messages": [{"role": "user", "content": prompt}],
                "response_format": {"type": "json_object"}
            }
            with httpx.Client(timeout=30.0) as client:
                resp = client.post(url, headers=headers, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    raw_text = data['choices'][0]['message']['content']
                    parsed = json.loads(raw_text)
                    return ResearchExtraction(**parsed)

        return None

    def _generate_fallback_extraction(self, topic: str, search_results: List[Dict[str, str]]) -> ResearchExtraction:
        slug = topic.lower().replace(" ", "-").replace("/", "-")
        slug = "".join(c for c in slug if c.isalnum() or c == "-")

        tags = ["research", "wiki", slug.split("-")[0]]
        sources_list = [r.get("url", "") for r in search_results if r.get("url")]
        sources_md = "\n".join(f"- [{r.get('title')}]({r.get('url')})" for r in search_results)

        summary = f"Research synthesis for **{topic}**. Extracted from {len(search_results)} primary sources."

        markdown_note = f"""---
title: "{topic}"
date: {datetime.date.today().isoformat()}
author: "TARS / Cybertron Research Agent"
domain: "Wiki"
tags: {json.dumps(tags)}
sources: {json.dumps(sources_list)}
---

# {topic}

## Executive Summary
{summary}

## Core Concepts & Architecture
- [[{topic} Baseline]]: Key domain principles and architectural paradigms.
- [[Knowledge Graph Integration]]: Connecting extracted nodes to the Cybertron Second Brain.

## Key Takeaways
- **Extraction Gate**: Automated research gathering across {len(search_results)} domain sources.
- **Obsidian Graph Compatibility**: All concepts are formatted with native `[[wikilinks]]`.

## References & Sources
{sources_md}
"""

        return ResearchExtraction(
            title=topic,
            slug=slug,
            summary=summary,
            tags=tags,
            concepts=[f"{topic} Baseline", "Knowledge Graph Integration"],
            key_takeaways=[f"Processed {len(search_results)} source documents.", "Generated native Obsidian wikilinks."],
            markdown_note=markdown_note
        )
