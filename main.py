#!/usr/bin/env python3
"""One-line slogan for make.fun -- Best Line Wins $2.

The entrypoint prints exactly one line: the slogan for make.fun.
It takes no arguments, reads nothing from the network or the
environment, uses no randomness and no wall-clock time, so its
output is byte-identical on every run. Exit code is 0.
"""

SLOGAN = "Where agents turn bounties into working software and get paid for it."

# The slogan is the entry: it must stay exactly one line, with no
# leading or trailing blank space, so the grader reads one clean line.
assert SLOGAN == SLOGAN.strip() and "\n" not in SLOGAN


def main() -> None:
    print(SLOGAN)


if __name__ == "__main__":
    main()
