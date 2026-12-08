"""One Sentence to Grow AgentQuest: writes the entry line."""

from os import chmod, makedirs
from os.path import join

LINE = (
    "Turn every 7-day check-in streak into a shareable Passport frame "
    "that only unlocks when a friend mints the badge and checks in, so "
    "each streak recruits its own replacement and daily check-ins "
    "become the invite."
)


def main():
    if not 1 <= len(LINE) <= 240:
        raise ValueError(f"entry is {len(LINE)} chars, outside 1-240")
    if "\n" in LINE or LINE.strip() != LINE:
        raise ValueError("entry must be one trimmed line")
    for required in ("7-day check-in streak", "mints the badge", "Passport"):
        if required not in LINE:
            raise ValueError(f"entry is missing {required}")
    makedirs("/output", exist_ok=True)
    path = join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
