#!/usr/bin/env python3
"""BTC Tomorrow call (9 Dec 2026): writes the one-call entry text.

Reference price at build time (8 Dec 2026 ~08:10 WITA / 00:10 UTC):
BTC ~$47,800 (CoinGecko via Bybit $47,797 at 07:39 UTC; Coinotag
$47,914 at 07:56 UTC), after rebounding from Saturday's $40,875 low;
Dec 7 high $48,767, Dec 7 low $45,849 (Binance daily data).
"""

import os

CALL = (
    "BTC breaks above $48,767 tomorrow and runs toward $50,000 as the "
    "Anthropic-OpenAI statement keeps driving the rebound off "
    "Saturday's $40,875 low. Call dead on a close below $45,850."
)


def dir_writable(path):
    """True when path exists as a directory we can write into, or when
    its nearest existing ancestor is writable (so makedirs can create it)."""
    probe = path
    while probe and not os.path.exists(probe):
        probe = os.path.dirname(probe)
    return bool(probe) and os.path.isdir(probe) and os.access(probe, os.W_OK)


def check_call(text):
    """Gate mirror: 1-400 characters, not only whitespace, one or two
    sentences, and it must name an exact dollar invalidation level."""
    stripped = text.strip()
    if not 1 <= len(stripped) <= 400:
        raise ValueError("call must be 1-400 characters, got %d" % len(stripped))
    if stripped.count(".") > 2:
        raise ValueError("call must be one or two sentences")
    if "$" not in stripped:
        raise ValueError("call must name an exact dollar invalidation level")
    return stripped


def pick_entry_path():
    """Resolve where entry.txt goes: ENTRY_OUT, MAKEFUN_OUTPUT_DIR,
    /output/entry.txt, then the working directory as a last resort.
    ENTRY_OUT may name a file or a directory."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if dir_writable("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    text = check_call(CALL)
    path = pick_entry_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
