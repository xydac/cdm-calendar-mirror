#!/usr/bin/env python3
"""Extract the clean VCALENDAR block from a Wayback-archived CDM ICS response.

The archived response has junk <script> blocks prepended before the real ICS.
This slices the exact bytes from BEGIN:VCALENDAR through END:VCALENDAR (inclusive),
preserving CRLF line endings, and writes them to the output path.
Exits non-zero if the block is missing or malformed.
"""
import html
import sys

def extract(src: str, dst: str) -> int:
    with open(src, "rb") as f:
        data = f.read()
    start = data.find(b"BEGIN:VCALENDAR")
    end = data.find(b"END:VCALENDAR")
    if start == -1 or end == -1 or end < start:
        print(f"ERROR: no VCALENDAR block in {src} ({len(data)} bytes)", file=sys.stderr)
        return 1
    end += len(b"END:VCALENDAR")
    block = data[start:end]
    # The archived (browser-UA) response HTML-encodes some chars (e.g. &#039;
    # for apostrophes). Decode entities so the ICS matches the real feed.
    block = html.unescape(block.decode("utf-8", "replace")).encode("utf-8")
    # sanity: balanced VEVENTs, required header props present
    n_events = block.count(b"BEGIN:VEVENT")
    if n_events == 0:
        print("ERROR: VCALENDAR block contains no VEVENTs", file=sys.stderr)
        return 1
    for req in (b"VERSION:2.0", b"PRODID:", b"CALSCALE:GREGORIAN"):
        if req not in block:
            print(f"ERROR: missing required property {req.decode()}", file=sys.stderr)
            return 1
    if block.count(b"BEGIN:VEVENT") != block.count(b"END:VEVENT"):
        print("ERROR: unbalanced VEVENT blocks", file=sys.stderr)
        return 1
    with open(dst, "wb") as f:
        f.write(block + b"\r\n")
    print(f"OK: extracted {len(block)} bytes, {n_events} VEVENTs -> {dst}")
    return 0

if __name__ == "__main__":
    sys.exit(extract(sys.argv[1], sys.argv[2]))