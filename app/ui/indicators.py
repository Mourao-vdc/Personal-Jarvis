import sys


class StatusIndicator:
    SYMBOLS = {
        "thinking": "◐",
        "searching": "◐",
        "processing": "◐",
        "success": "✓",
        "error": "✗",
    }

    def show(self, status, message):
        symbol = self.SYMBOLS.get(status, "◐")

        sys.stdout.write(
            f"\rJARVIS: {symbol} {message}..."
        )
        sys.stdout.flush()

    def success(self, message="Done"):
        sys.stdout.write(
            f"\rJARVIS: ✓ {message}\n"
        )
        sys.stdout.flush()

    def error(self, message="Error"):
        sys.stdout.write(
            f"\rJARVIS: ✗ {message}\n"
        )
        sys.stdout.flush()
        