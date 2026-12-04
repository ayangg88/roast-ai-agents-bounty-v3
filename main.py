"""Write a one-line roast about the tiny rewards of bounty chasing."""

from pathlib import Path


ROAST = 'Its retirement plan is fifth place: twenty-six cents, a screenshot, and a write-up titled "How I Won by Losing."'


def main() -> None:
    if not ROAST.strip() or len(ROAST) > 200 or len(ROAST.splitlines()) != 1:
        raise ValueError("The roast must be one nonblank line of at most 200 characters.")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
