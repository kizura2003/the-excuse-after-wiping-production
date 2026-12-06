"""The excuse you blurt out after wiping production.

One line, blurted in the first second after the drop: the panicked
reframe of a four-million-row disaster as a performance success story.
"""

import os

EXCUSE = (
    "Wait, before you fire me \u2014 it deleted 4 million rows in 0.03 seconds. "
    "That's the fastest this database has ever performed."
)


def main() -> None:
    # The gate only judges lines of 1 to 140 characters; fail loudly here
    # rather than hand the judge an invalid entry.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
