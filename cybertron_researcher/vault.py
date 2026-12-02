import os
from pathlib import Path
from typing import Dict, Any, Optional
import httpx
from .config import settings


class VaultClient:
    """Manages publishing research notes to the Cybertron Second Brain vault."""

    def __init__(
        self,
        gateway_url: Optional[str] = None,
        vault_root: Optional[Path] = None
    ):
        self.gateway_url = (gateway_url or settings.mcp_gateway_url).rstrip("/")
        self.vault_root = Path(vault_root or settings.vault_root)

    def write_note(
        self,
        relative_path: str,
        content: str,
        tags: Optional[list[str]] = None,
        mode: str = "auto"
    ) -> Dict[str, Any]:
        """
        Publish a note to the vault.
        Modes:
          - 'gateway': Force write via MCP Gateway HTTP endpoint.
          - 'direct': Force direct filesystem write to vault directory.
          - 'auto': Attempt Gateway write first; fallback to direct filesystem write.
        """
        if mode in ("gateway", "auto"):
            result = self._write_via_gateway(relative_path, content, tags or [])
            if result.get("success"):
                return result
            if mode == "gateway":
                return result

        # Direct filesystem fallback
        return self._write_direct(relative_path, content)

    def _write_via_gateway(
        self,
        relative_path: str,
        content: str,
        tags: list[str]
    ) -> Dict[str, Any]:
        url = f"{self.gateway_url}/vault/write"
        payload = {
            "relative_path": relative_path,
            "content": content,
            "author_agent": "TARS",
            "domain": "Wiki",
            "tags": tags,
            "mode": "overwrite"
        }

        try:
            with httpx.Client(timeout=10.0) as client:
                resp = client.post(url, json=payload)
                if resp.status_code == 200:
                    return {
                        "success": True,
                        "mode_used": "gateway",
                        "relative_path": relative_path,
                        "gateway_response": resp.json()
                    }
                return {
                    "success": False,
                    "mode_used": "gateway",
                    "error": f"Gateway HTTP {resp.status_code}: {resp.text}"
                }
        except Exception as e:
            return {
                "success": False,
                "mode_used": "gateway",
                "error": f"Gateway connection error: {str(e)}"
            }

    def _write_direct(self, relative_path: str, content: str) -> Dict[str, Any]:
        try:
            target_file = self.vault_root / relative_path
            target_file.parent.mkdir(parents=True, exist_ok=True)
            target_file.write_text(content, encoding="utf-8")
            return {
                "success": True,
                "mode_used": "direct",
                "relative_path": relative_path,
                "absolute_path": str(target_file)
            }
        except Exception as e:
            return {
                "success": False,
                "mode_used": "direct",
                "error": f"Direct file write error: {str(e)}"
            }
