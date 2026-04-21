def _check_rich():
    # lazy import
    try:
        from rich.console import Console
        return Console()
    except ImportError:
        raise ImportError(
            "Rich no está instalado. Instalalo con: pip install rich"
        )

def print_color(text, color="white", bold=False, italic=False, underline=False):
    console = _check_rich()

    # import local para no romper dependencias al importar el modulo
    from .rich_colors import RichColor

    style = RichColor.style(
        color=color,
        bold=bold,
        italic=italic,
        underline=underline
    )

    console.print(text, style=style)

def success(msg):
    console = _check_rich()
    console.print(f"[+] {msg}", style="bold green")


def error(msg):
    console = _check_rich()
    console.print(f"[!] {msg}", style="bold red")
