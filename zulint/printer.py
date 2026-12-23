import os
import sys
from itertools import cycle

_use_color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")

# Terminal color codes for differentiating linters.
BOLDRED = "\x1B[1;31m" if _use_color else ""
GREEN = "\x1b[32m" if _use_color else ""
YELLOW = "\x1b[33m" if _use_color else ""
BLUE = "\x1b[34m" if _use_color else ""
MAGENTA = "\x1b[35m" if _use_color else ""
CYAN = "\x1b[36m" if _use_color else ""
ENDC = "\033[0m" if _use_color else ""

colors = cycle([GREEN, YELLOW, BLUE, MAGENTA, CYAN])


def print_err(name: str, color: str, line: str) -> None:
    print(
        "{color}{name}{pad}|{end} {red_color}{line!s}{end}".format(
            color=color,
            name=name,
            pad=" " * max(0, 10 - len(name)),
            red_color=BOLDRED,
            line=line.rstrip(),
            end=ENDC,
        ),
        flush=True,
    )
