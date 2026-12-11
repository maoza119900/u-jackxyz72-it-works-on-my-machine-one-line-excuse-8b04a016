#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Prints exactly one line: an original excuse for why the code only
runs on one laptop on Earth. No arguments, no input, no network,
no randomness, no timestamps -- the same line on every run, so two
runs are byte-for-byte identical. Stdout holds that single line
and nothing else. The excuse itself is one line of 191 characters,
under the competition's 200-character limit.
"""

EXCUSE = (
    "It works on my machine \u2014 the only laptop on Earth still "
    "running Node 14, a hosts file I hacked in 2019, and a .env I "
    "typed from memory at 2 a.m.; prod died at 9:03, live, in front "
    "of the CEO."
)


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
