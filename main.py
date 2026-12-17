"""Excuse text after waking two hours late, draft.

Under 25 words, apologetic first, funny last: the alarm clock gets
blamed in a way that sounds like a breakup. Draft wording.
"""

# Dropped the trailing "now": "sleeping separately" lands harder as
# the final beat, and the message stays well under 25 words.
LINE = (
    "Sorry, I overslept by two hours. I'm on my way and will stay "
    "late. My alarm and I are now sleeping separately."
)


def main() -> None:
    assert len(LINE) <= 180 and len(LINE.split()) < 25
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
