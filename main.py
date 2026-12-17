"""Write the late-to-work excuse entry to /output/entry.txt."""

import os

ENTRY = 'I was on time until my calendar reminded me about the meeting, and I spent ten minutes arguing with it about whose fault that was.'


def output_dir():
    """Prefer the grader's /output, fall back to a local output/ folder."""
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
