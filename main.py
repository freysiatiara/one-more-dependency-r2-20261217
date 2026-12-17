"""Write the one-line entry for the make.fun bounty."""

LINE = (
    "I could copy the three lines, but then I'd own them; "
    "installing the package lets a stranger in Ohio own my future bugs."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
