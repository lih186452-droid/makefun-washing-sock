"""Write a washer's excuse that turns into a demand.

The lone bath mat makes the washer walk. Calling the walk barefoot
sets up the count of four feet and leaves Brian owing three socks.
"""

from pathlib import Path

MESSAGE = (
    "I ate one sock, Brian. You put ONE bath mat in me at midnight and I walked "
    "barefoot across the basement. I have four feet. Go get the other three."
)


def main():
    assert len(MESSAGE) <= 160
    assert MESSAGE.splitlines() == [MESSAGE]
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
