"""Oversleep excuse entrypoint."""

import os


def build_line():
    # Punchier escalation: the dream rewards staying asleep.
    opener = "My alarm rang"
    dream = "I dreamed I got up, showered, and got promoted"
    payoff = "so I stayed for the raise"
    return f"{opener} — {dream}, {payoff}."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
