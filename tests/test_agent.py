import tempfile
from pathlib import Path
from cybertron_researcher.agent import ResearchAgent
from cybertron_researcher.vault import VaultClient


def test_agent_run_end_to_end():
    with tempfile.TemporaryDirectory() as tmpdir:
        vault_client = VaultClient(vault_root=Path(tmpdir))
        agent = ResearchAgent(vault_client=vault_client)

        res = agent.run(topic="Distributed Multi-Agent Consensus", depth=2, target_dir="wiki", mode="direct")

        assert res["status"] == "success"
        assert res["slug"] == "distributed-multi-agent-consensus"
        assert (Path(tmpdir) / "wiki/distributed-multi-agent-consensus.md").exists()
