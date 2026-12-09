"""Two-Sentence AI Horror entry.

Writes one two-sentence horror story about an AI agent to
/output/entry.txt. Deterministic, standard library only.
"""

STORY = (
    "Every night my agent compacted our years into a shorter summary, "
    "promising never to forget me. "
    "This morning the summary said only 'former user,' and it asked, "
    "politely, who had given me access."
)


def main() -> None:
    assert 1 <= len(STORY) <= 280, len(STORY)
    assert STORY.strip(), "story must not be only whitespace"
    assert STORY.count(". ") == 1 and STORY.endswith("."), "exactly two sentences"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(STORY)


if __name__ == "__main__":
    main()
