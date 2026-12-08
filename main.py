"""Entry for the One Sentence to Grow AgentQuest bounty.

Writes exactly one sentence to /output/entry.txt.
"""

SENTENCE = (
    "Let users mint a starter badge for their profile that gains a "
    "visible level and streak flame with each daily check-in and loses "
    "the flame if a day is missed, so minting starts a badge they must "
    "return daily to grow."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
