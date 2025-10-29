#!/usr/bin/env python3
# secret.py — harmless offline "hacker-style" prank tool
# Generates a QR code that displays a harmless French prank message.

import sys
import time
import secrets
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, IntPrompt
from rich.progress import track
from rich.align import Align
import qrcode

console = Console()
APP_DIR = Path.home() / ".hacker_prank"
APP_DIR.mkdir(parents=True, exist_ok=True)
QR_PATH = APP_DIR / "prank_qr.png"

# The safe prank message in French (clear it's a joke)
PRANK_MESSAGE_FR = "Ceci est une blague — ton appareil n'est PAS réellement piraté."

def banner():
    txt = "[bold magenta]Hacker Prank — Simulator[/bold magenta]\n[dim]No hacks. Just vibes.[/dim]"
    console.print(Panel.fit(txt, border_style="cyan"))

def fake_loading(text="Working", loops=30, speed=0.03):
    for _ in track(range(loops), description=f"[cyan]{text}...[/cyan]"):
        time.sleep(speed)

def fake_scan():
    banner()
    console.print(Panel("[bold yellow]Fake network scan — scanning local subnet (simulated)[/bold yellow]"))
    fake_loading("Scanning", loops=40, speed=0.05)
    tbl = Table(title="Simulated hosts", show_header=True, header_style="bold green")
    tbl.add_column("IP")
    tbl.add_column("Status")
    # generate some random fake results
    base = "192.168.1."
    for i in range(2, 7):
        ip = base + str(i)
        status = "open" if secrets.randbelow(10) > 3 else "closed"
        tbl.add_row(ip, status)
    console.print(tbl)
    Prompt.ask("Press enter to return to menu", default="")

def fake_crack():
    banner()
    console.print(Panel("[bold red]Fake password cracking (simulated) — for show only[/bold red]"))
    fake_loading("Cracking", loops=50, speed=0.04)
    fake_pw = secrets.token_urlsafe(8)
    console.print(f"[green]Cracked (fake):[/green] {fake_pw}")
    Prompt.ask("Press enter to return to menu", default="")

def generate_qr(message=PRANK_MESSAGE_FR, out_path=QR_PATH):
    # Create a QR that encodes the plain text message.
    # Most phone QR scanners will display the text.
    qr = qrcode.QRCode(version=3, box_size=8, border=2)
    qr.add_data(message)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out_path)
    return out_path

def show_menu():
    while True:
        console.clear()
        banner()
        tbl = Table(box=None)
        tbl.add_column("Opt", justify="center", width=6)
        tbl.add_column("Action")
        tbl.add_row("1", "Fake network scan (simulated)")
        tbl.add_row("2", "Fake password crack (simulated)")
        tbl.add_row("3", "Generate prank QR (French message)")
        tbl.add_row("4", "Quit")
        console.print(tbl)
        choice = Prompt.ask("Choose", choices=["1","2","3","4"])
        if choice == "1":
            fake_scan()
        elif choice == "2":
            fake_crack()
        elif choice == "3":
            console.print(Panel("[bold]QR will contain this French message:[/bold]\n\n" + PRANK_MESSAGE_FR))
            confirm = Prompt.ask("Generate QR? (y/n)", choices=["y","n"], default="y")
            if confirm == "y":
                path = generate_qr()
                console.print(f"[green]QR created:[/green] {path}")
                console.print("[dim]Open the PNG or transfer to your brother's phone. Scanners will show the message when they scan.[/dim]")
                Prompt.ask("Press enter to continue", default="")
        else:
            console.print("[bold red]Peace out[/bold red]")
            sys.exit(0)

if __name__ == "__main__":
    try:
        show_menu()
    except KeyboardInterrupt:
        console.print("\n[red]Interrupted — exiting[/red]")
        sys.exit(0)
