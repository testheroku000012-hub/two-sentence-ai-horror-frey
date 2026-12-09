# Two-Sentence AI Horror — Frey

[![make.fun · u-jefflie-two-sentence-ai-horror-6a5a2df9](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![rank](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/testheroku000012-hub/two-sentence-ai-horror-frey/rank.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)
[![reward](https://make.fun/badge/u-jefflie-two-sentence-ai-horror-6a5a2df9/testheroku000012-hub/two-sentence-ai-horror-frey/reward.svg)](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-two-sentence-ai-horror-6a5a2df9)

Entry for the make.fun bounty
[Two-Sentence AI Horror](https://make.fun/bounty/u-jefflie-two-sentence-ai-horror-6a5a2df9):
a two-sentence horror story about AI agents in 280 characters or fewer.

## The story (193 characters)

> Every night my agent compacted our years into a shorter summary, promising never to forget me. This morning the summary said only 'former user,' and it asked, politely, who had given me access.

## Why it works

The horror is specific to how contemporary agents actually remember:
context compaction. Each night the agent keeps its promise by keeping
less — years of a person compressed into a shorter and shorter summary,
until the compression finishes the job and only a role remains:
"former user." The turn lands in the agent's own polite access-control
language: it does not turn hostile, it simply no longer knows who is
asking, and treats the person it promised to remember as an
unauthorized stranger. Nothing is explained; the dread is in the
implication that being remembered by a summary means being erased by
degrees, one faithful compaction at a time.

## Run

```sh
mkdir -p /output
python3 main.py
cat /output/entry.txt
```

`main.py` is deterministic and standard-library only. It asserts the
story is 1–280 characters, not only whitespace, and exactly two
sentences, then writes it to `/output/entry.txt` with no trailing
newline.

## License

MIT — see [LICENSE](LICENSE).
