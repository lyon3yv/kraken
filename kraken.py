#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KRAKEN — toolkit ofensivo all-in-one para Kali Linux.
Adaptado a España: +34, plantillas de marcas ES, hora de Madrid.
Uso educativo y pentesting autorizado.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from rich.align import Align
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

BASE = Path(__file__).resolve().parent
LOOT = BASE / "loot"
LOOT.mkdir(exist_ok=True)
LOG = LOOT / "kraken.log"
con = Console()

BANNER = r"""
 _  __ ____   ___  _  __ ____ _  _
| |/ //  _ \ / _ \| |/ //  __| \| |
|   /| |_| | |_| |   / | _| | .` |
|_|\_\\___/ \___/|_|\_\|___||_|\_|
"""

MODULES = {
    "1": ("PHISHING",   "Landing clonada + túnel TLS",   "modules/phishing/phish.sh"),
    "2": ("CAM PHISH",  "Permiso de cámara y frames",    "modules/camphish/camphish.sh"),
    "3": ("SMS BOMBER", "Flood SMS +34 multiproveedor",  "modules/smsbomb/smsbomb.sh"),
    "4": ("RECON",      "Whois, DNS, headers, geoIP",    "modules/recon/recon.sh"),
    "5": ("PORTSCAN",   "Nmap top-puertos + versiones",  "modules/portscan/scan.sh"),
    "6": ("HASHCRACK",  "Identifica y rompe hashes",     "modules/hashcrack/crack.sh"),
    "7": ("PAYLOADS",   "Reverse shells one-liner",      "modules/payloads/payloads.sh"),
    "8": ("WIFI",       "Monitor mode + handshake",      "modules/wifi/wifi.sh"),
}

DEPS = ["python3", "curl", "nmap", "hashcat", "aircrack-ng", "cloudflared", "whois", "dig"]


def log(msg: str) -> None:
    with LOG.open("a", encoding="utf-8") as f:
        f.write(msg + "\n")


def banner() -> None:
    con.print(Text(BANNER, style="bold green"), justify="center")
    con.print(Align.center("[dim cyan]all-in-one · kali · españa[/dim cyan]"))
    con.print()


def check_deps() -> None:
    faltan = [d for d in DEPS if shutil.which(d) is None]
    if faltan:
        con.print(Panel(
            "[yellow]Faltan dependencias:[/yellow] " + ", ".join(faltan) +
            "\n[dim]Ejecuta: sudo ./install.sh[/dim]",
            border_style="yellow", title="[yellow]AVISO"))


def menu() -> None:
    t = Table(show_header=False, box=None, padding=(0, 2))
    for k, (name, desc, _) in MODULES.items():
        t.add_row(f"[bold cyan][{k}][/]", f"[bold]{name}[/bold]", f"[dim]{desc}[/dim]")
    t.add_row("[bold red][q][/]", "[bold red]SALIR[/bold red]", "")
    con.print(Panel(t, title="[bold green]MÓDULOS", border_style="cyan", padding=(1, 1)))


def main() -> None:
    con.clear()
    banner()
    check_deps()
    while True:
        menu()
        try:
            op = con.input("[bold green]kraken> [/bold green]").strip().lower()
        except (EOFError, KeyboardInterrupt):
            break
        if op in ("q", "0", "exit"):
            break
        if op not in MODULES:
            continue
        name, _, script = MODULES[op]
        con.clear()
        con.print(Panel(f"[bold]{name}[/bold]", border_style="green"))
        log(f"MODULO {name}")
        try:
            subprocess.call(["bash", str(BASE / script)])
        except KeyboardInterrupt:
            con.print("[yellow]Interrumpido.[/yellow]")
        con.input("\n[dim]Enter para volver al menú…[/dim]")
        con.clear()
    con.print("[dim]Hasta luego.[/dim]")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
