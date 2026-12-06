"""The 2027 Chaos Forecast Open — single-line entry.

Writes the forecast line to /output/entry.txt (1-140 chars).
Stdlib only, no network.
"""

ENTRY = (
    "By March 2027 the Dow sheds 31% in nine days, Ohio ATMs spit "
    "receipts instead of cash, and a dad sighs, "
    "'Not again \u2014 not like 2008.'"
)

assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"

if __name__ == "__main__":
    import os

    # Gate: exactly one line, 1-140 chars, no trailing newline in the file.
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify what was actually written.
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert written == ENTRY, "written entry does not match ENTRY"
    assert 1 <= len(written) <= 140
    print(written)
    print(f"chars: {len(written)}")
