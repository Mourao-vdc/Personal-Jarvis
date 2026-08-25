import sys


class StatusIndicator:
    SYMBOLS = {
        "thinking": "◐",
        "searching": "◐",
        "processing": "◐",
        "success": "✓",
        "error": "✗",
    }

    def _clear_line(self):
        sys.stdout.write("\033[2K\r")
        sys.stdout.flush()

    def show(self, status, message):
        symbol = self.SYMBOLS.get(status, "◐")

        self._clear_line()
        sys.stdout.write(
            f"JARVIS: {symbol} {message}..."
        )
        sys.stdout.flush()

    def success(self, message="Done"):
        self._clear_line()
        sys.stdout.write(
            f"JARVIS: ✓ {message}\n"
        )
        sys.stdout.flush()

    def error(self, message="Error"):
        self._clear_line()
        sys.stdout.write(
            f"JARVIS: ✗ {message}\n"
        )
        sys.stdout.flush()
        