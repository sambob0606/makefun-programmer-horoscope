from pathlib import Path

LINE = "Virgo: this week you will enjoy one short meeting, one boring deploy, and one 'nit' that returns wearing an architecture diagram."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
