# Cybertron Researcher (`cybertron-researcher`)

Autonomous Research Agent pipeline for extracting topic intelligence, synthesizing structured insights, and writing Obsidian-compatible Wiki notes to the Cybertron Second Brain.

## Key Features

- **Autonomous Topic Discovery**: Given any research topic, automatically expands search vectors and collects web intelligence.
- **LLM Synthesis Engine**: Synthesizes unstructured findings into structured executive summaries, core concepts, key takeaways, and `[[wikilink]]` references.
- **Dual-Mode Vault Publishing**:
  - **Gateway Mode**: Interacts directly with Cybertron's Centralized MCP Gateway (`http://localhost:9000/vault/write`) with atomic locks and vector embeddings.
  - **Direct Mode**: Fallback direct file writer for Obsidian vaults (`/opt/cybertron/vaults/second_brain/wiki/`).
- **Obsidian Second Brain Standards**: Generates full YAML frontmatter metadata, standard tags, cross-link tags, and source citations.

## Quickstart

### Installation

```bash
# Clone the repository
git clone https://github.com/K-J-Web-Designs/cybertron-researcher.git
cd cybertron-researcher

# Install in editable mode
pip install -e .
```

### Environment Configuration

Create a `.env` file or export your LLM credentials:

```bash
cp .env.example .env
export GEMINI_API_KEY="your-api-key"
```

### Usage

```bash
# Run research on a topic
cyber-research --topic "Quantum Error Correction in 2026" --depth 3

# Specify custom target vault directory
cyber-research --topic "Agentic AI Orchestration" --target-dir "wiki" --mode auto
```

### Python API

```python
from cybertron_researcher.agent import ResearchAgent

agent = ResearchAgent()
result = agent.run(topic="Vector Databases & Graph RAG", depth=3)
print(f"Published wiki note: {result['relative_path']}")
```

## License

MIT
