import os
from pathlib import Path
from typing import Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field

# Automatically load system or local .env if present
env_paths = [
    Path.cwd() / ".env",
    Path("/opt/cybertron/.env"),
    Path.home() / ".env"
]
for p in env_paths:
    if p.exists():
        load_dotenv(dotenv_path=p)
        break


class Settings(BaseModel):
    gemini_api_key: Optional[str] = Field(default_factory=lambda: os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"))
    openrouter_api_key: Optional[str] = Field(default_factory=lambda: os.getenv("OPENROUTER_API_KEY"))
    mcp_gateway_url: str = Field(default_factory=lambda: os.getenv("MCP_GATEWAY_URL", "http://localhost:9000"))
    vault_root: Path = Field(default_factory=lambda: Path(os.getenv("VAULT_ROOT", "/opt/cybertron/vaults/second_brain")))
    default_vault_subdir: str = Field(default_factory=lambda: os.getenv("DEFAULT_VAULT_SUBDIR", "wiki"))
    default_search_depth: int = Field(default_factory=lambda: int(os.getenv("DEFAULT_SEARCH_DEPTH", "3")))
    llm_model: str = Field(default_factory=lambda: os.getenv("LLM_MODEL", "gemini-2.5-flash"))


settings = Settings()
