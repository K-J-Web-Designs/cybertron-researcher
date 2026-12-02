# Cybertron Researcher Project Rules & Operational Directives

> **Authority:** Binding operational rules for all AI coding agents operating within the `cybertron-researcher` repository.  
> **Core References:** `/opt/cybertron/vaults/second_brain/context_rules.md`

---

## 1. Scope & System Architecture

`cybertron-researcher` is an autonomous research tool designed to take a high-level research topic, perform web discovery, synthesize findings via LLM, format structured Obsidian notes with YAML frontmatter and `[[wikilinks]]`, and publish them directly into the **Cybertron Second Brain Wiki** via the Centralized MCP Gateway (`http://localhost:9000`) or direct filesystem access (`/opt/cybertron/vaults/second_brain/wiki/`).

---

## 2. Code Standards & Architecture

1. **Strict Type Hints:** All Python code must use explicit type annotations (`pydantic` models for structured data).
2. **Dual-Mode Vault Publishing:** Vault integration MUST attempt publishing through the Centralized MCP Gateway (`POST :9000/vault/write`) first, falling back gracefully to direct filesystem persistence if the gateway is unreachable.
3. **Obsidian Compatibility:** Every generated Markdown note MUST include standard YAML frontmatter:
   - `tags`: List of relevant domain tags.
   - `created`: ISO 8601 timestamp.
   - `author`: `TARS / Cybertron Research Agent`.
   - `domain`: `Wiki` / `Academic` / `Architecture`.
   - `source_urls`: List of scraped sources.
4. **Verification Requirement:** Code changes must pass unit tests executed via `pytest`.
