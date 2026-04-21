class Color:
    RESET = "\033[0m"
    BOLD = "\033[1m"

    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"


def print_color(text, color="", bold=False):
    style = ""
    if bold:
        style += Color.BOLD
    if color:
        style += color
    print(f"{style}{text}{Color.RESET}")


def success(msg):
    print_color(f"[+] {msg}", Color.GREEN, True)


def error(msg):
    print_color(f"[!] {msg}", Color.RED, True)
