import tempfile
from pathlib import Path
from cybertron_researcher.vault import VaultClient


def test_vault_direct_write():
    with tempfile.TemporaryDirectory() as tmpdir:
        client = VaultClient(vault_root=Path(tmpdir))
        rel_path = "wiki/test_note.md"
        content = "# Test Note\n\nDirect write test."
        result = client.write_note(rel_path, content, mode="direct")

        assert result["success"] is True
        assert result["mode_used"] == "direct"
        assert (Path(tmpdir) / rel_path).exists()
        assert (Path(tmpdir) / rel_path).read_text() == content
