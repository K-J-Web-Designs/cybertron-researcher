import json
import sys
import click
from .agent import ResearchAgent


@click.command()
@click.option("--topic", "-t", required=True, help="Research topic or query to investigate.")
@click.option("--depth", "-d", default=3, help="Number of search sources to crawl (default: 3).")
@click.option("--target-dir", default="wiki", help="Target subfolder in Second Brain (default: wiki).")
@click.option("--mode", type=click.Choice(["auto", "gateway", "direct"]), default="auto", help="Vault publishing mode.")
@click.option("--json-output", is_flag=True, help="Output result as JSON.")
def main(topic: str, depth: int, target_dir: str, mode: str, json_output: bool):
    """Cybertron Autonomous Research Agent CLI."""
    if not json_output:
        click.echo(f"[*] Starting Cybertron Research Agent for topic: '{topic}'...")

    agent = ResearchAgent()
    result = agent.run(topic=topic, depth=depth, target_dir=target_dir, mode=mode)

    if json_output:
        click.echo(json.dumps(result, indent=2))
        return

    if result["status"] == "success":
        click.echo(f"[+] Research completed in {result['elapsed_seconds']:.2f}s.")
        click.echo(f"[+] Vault Note Created: {result['relative_path']}")
        click.echo(f"[+] Mode Used: {result['vault_write'].get('mode_used')}")
        click.echo("[+] Extracted Concepts:")
        for concept in result["concepts_extracted"]:
            click.echo(f"    - [[{concept}]]")
    else:
        click.echo(f"[-] Research pipeline failed: {result['vault_write'].get('error')}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
