"""One panicked text to the boss, two hours after the alarm should have won."""

# The excuse: short enough to fire off with one thumb while pulling on shoes,
# honest about the two hours, and blaming the only culprit available.
MESSAGE = (
    "Boss, I'm two hours late because my body filed for PTO without "
    "telling me. I've denied the request. On my way now."
)


def main() -> None:
    """Write the message where the grader expects it, with a local fallback."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(MESSAGE + "\n")
    except OSError:
        # Local test runs have no /output; drop the file beside the program.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
