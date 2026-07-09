import os
import sys
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

# 🔥 path fix (taaki direct run bhi chale)
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from providers.dns.provider import DNSProvider
from providers.whois.provider import WhoisProvider
from providers.files.metadata import MetadataProvider
from core.reporting.report import save_report

console = Console()


def clean_target(target: str):
    target = target.strip()

    # URL diya ho to domain extract karo
    if target.startswith("http://") or target.startswith("https://"):
        target = target.split("//")[1].split("/")[0]

    return target


def add_dict_to_table(table, section_name, data):
    if not isinstance(data, dict):
        table.add_row(section_name, "-", str(data))
        return

    for key, value in data.items():
        if isinstance(value, list):
            pretty_value = "\n".join(str(v) for v in value) if value else "-"
        elif isinstance(value, dict):
            pretty_value = "\n".join(f"{k}: {v}" for k, v in value.items()) if value else "-"
        else:
            pretty_value = str(value)

        table.add_row(section_name, str(key), pretty_value)
        section_name = ""


def show_results_table(mode, target, results):
    title = f"AstraOSINT - {mode.upper()} - {target}"
    table = Table(title=title, box=box.ROUNDED, show_lines=True)
    table.add_column("Section", style="cyan", no_wrap=True)
    table.add_column("Field", style="magenta", no_wrap=True)
    table.add_column("Value", style="green")

    for section, data in results.items():
        add_dict_to_table(table, section, data)

    console.print(table)


def interactive_mode():
    console.print(Panel.fit("[bold cyan]AstraOSINT Interactive Mode[/bold cyan]"))

    console.print("\n[1] Domain Scan")
    console.print("[2] File Analysis\n")

    choice = input("Select mode (1/2): ").strip()

    if choice == "1":
        mode = "domain"
    elif choice == "2":
        mode = "file"
    else:
        console.print("[bold red]Invalid choice[/bold red]")
        return

    target = input("Enter target (URL / domain / file path): ").strip()
    target = clean_target(target)

    return mode, target


def main():
    # 🔥 Agar CLI arguments nahi diye → interactive mode
    if len(sys.argv) < 3:
        result = interactive_mode()
        if not result:
            return
        mode, target = result
    else:
        mode = sys.argv[1]
        target = clean_target(sys.argv[2])

    results = {}

    if mode == "domain":
        console.print(f"\n[bold cyan][+][/bold cyan] Scanning domain: [bold]{target}[/bold]")

        dns = DNSProvider()
        who = WhoisProvider()

        results["dns"] = dns.collect(target)
        results["whois"] = who.collect(target)

    elif mode == "file":
        console.print(f"\n[bold cyan][+][/bold cyan] Analyzing file: [bold]{target}[/bold]")

        meta = MetadataProvider()
        results["metadata"] = meta.collect(target)

    else:
        console.print("[bold red][-] Unknown mode[/bold red]")
        return

    report_file = save_report(target, results)

    console.print()
    show_results_table(mode, target, results)

    console.print(f"\n[bold green][+][/bold green] Report saved: [bold]{report_file}[/bold]\n")


if __name__ == "__main__":
    main()
