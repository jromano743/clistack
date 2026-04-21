import os
import time
import itertools
from datetime import datetime

class Logger:
    def __init__(
        self,
        use_rich=True,
        log_to_file=False,
        log_path="logs/",
        debug=False
    ):
        self.use_rich = use_rich
        self.log_to_file = log_to_file
        self.log_path = log_path
        self.debug_enabled = debug

        self._rich_console = None

        if use_rich:
            try:
                from rich.console import Console
                self._rich_console = Console()
            except ImportError:
                self.use_rich = False

        if self.log_to_file:
            if self.log_path.endswith(".log"):
                # es archivo → crear solo carpeta padre
                log_dir = os.path.dirname(self.log_path)
                if log_dir:
                    os.makedirs(log_dir, exist_ok=True)
            else:
                # es carpeta
                os.makedirs(self.log_path, exist_ok=True)



    # ---------- CORE ----------
    def _time(self):
        return datetime.now().strftime("%H:%M:%S")

    def _format(self, level, msg):
        return f"[{self._time()}] [{level}] {msg}"

    def _write_file(self, text):
        if not self.log_to_file:
            return

        # si es archivo fijo
        if self.log_path.endswith(".log"):
            file_path = self.log_path
        else:
            # si es carpeta → log por día
            date_str = datetime.now().strftime("%Y-%m-%d")
            file_path = os.path.join(self.log_path, f"{date_str}.log")

        with open(file_path, "a", encoding="utf-8") as f:
            f.write(text + "\n")



    def _ansi(self, text, color_code):
        return f"\033[{color_code}m{text}\033[0m"

    def _print(self, level, msg, color):
        formatted = self._format(level, msg)

        # consola
        if self.use_rich and self._rich_console:
            style = f"bold {color}"
            self._rich_console.print(formatted, style=style)
        else:
            color_map = {
                "red": "31",
                "green": "32",
                "yellow": "33",
                "blue": "34",
                "magenta": "35",
                "cyan": "36",
            }
            code = color_map.get(color, "37")
            print(self._ansi(formatted, code))

        # archivo
        self._write_file(formatted)

    # ---------- NIVELES ----------
    def info(self, msg):
        self._print("INFO", msg, "cyan")

    def success(self, msg):
        self._print("OK", msg, "green")

    def warning(self, msg):
        self._print("WARN", msg, "yellow")

    def error(self, msg):
        self._print("ERROR", msg, "red")

    def debug(self, msg):
        if self.debug_enabled:
            self._print("DEBUG", msg, "magenta")

    # ---------- PROGRESS ----------
    def progress(self, iterable, desc="Procesando"):
        if self.use_rich:
            try:
                from rich.progress import Progress

                total = len(iterable)
                progress = Progress()
                task = progress.add_task(desc, total=total)

                with progress:
                    for item in iterable:
                        yield item
                        progress.update(task, advance=1)

                return
            except ImportError:
                pass

        # fallback ANSI
        total = len(iterable)
        for i, item in enumerate(iterable, 1):
            print(f"\r{desc}: {i}/{total}", end="", flush=True)
            yield item
        print()

    # ---------- SPINNER ----------
    def spinner(self, message="Cargando...", duration=3):
        spinner = itertools.cycle(["|", "/", "-", "\\"])

        # Rich spinner
        if self.use_rich:
            try:
                from rich.live import Live
                from rich.text import Text

                console = self._rich_console

                with Live(console=console, refresh_per_second=10) as live:
                    end_time = time.time() + duration
                    while time.time() < end_time:
                        frame = next(spinner)
                        live.update(Text(f"{frame} {message}", style="cyan"))
                        time.sleep(0.1)
                return
            except ImportError:
                pass

        # fallback ANSI
        end_time = time.time() + duration
        while time.time() < end_time:
            frame = next(spinner)
            print(f"\r{frame} {message}", end="", flush=True)
            time.sleep(0.1)

        print("\r Done")
