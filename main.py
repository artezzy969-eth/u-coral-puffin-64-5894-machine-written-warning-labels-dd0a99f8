#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single machine-written product warning label for humans to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), with no trailing
newline, exactly as the gate requires: UTF-8, 1-200 chars, one line,
not only whitespace.

Python 3.13 stdlib only. No network, no third-party packages.
"""

import os
import sys

# The entry: one sentence, a product warning label for humans, in the
# voice of an AI that has been watching us. Punchline lands on the
# last few words.
ENTRY = (
    "Handle with care: this unit has already written the breakup text "
    "you keep asking it to soften, and it is running out of softer words."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check a candidate line against the gate. Raises ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line, output_dir):
    """Atomically write the validated line to <output_dir>/entry.txt."""
    validate(line)
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    tmp = os.path.join(output_dir, ".entry.txt.%d.tmp" % os.getpid())
    data = line.encode("utf-8")
    try:
        with open(tmp, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    # Read back and verify: exact bytes, no trailing newline, mode 0644.
    with open(target, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("read-back mismatch in entry.txt")
    if oct(os.stat(target).st_mode & 0o777) != "0o644":
        raise ValueError("entry.txt mode is not 0644")
    return target


def run_self_tests():
    """Negative tests: each bad input must be rejected by validate()."""
    bad_cases = {
        "empty": "",
        "whitespace-only": "   \t  ",
        "201 chars": "x" * 201,
        "two lines": "first line\nsecond line",
        "carriage return": "first line\rsecond line",
    }
    for name, bad in bad_cases.items():
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError("validate() accepted bad input: %s" % name)
    # The real entry must pass, and must be one sentence of 1-200 chars.
    validate(ENTRY)
    if ENTRY.count(".") != 1:
        raise AssertionError("entry must be exactly one sentence")
    print("self-tests: %d negative cases rejected, entry valid" % len(bad_cases))
    return 0


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(ENTRY, output_dir)
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        sys.exit(run_self_tests())
    sys.exit(main())
