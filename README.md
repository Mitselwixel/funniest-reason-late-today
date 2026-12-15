# One Line: The Funniest Reason You Are Running Late Today

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/Mitselwixel/funniest-reason-late-today/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/Mitselwixel/funniest-reason-late-today/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

A single-line entry for the make.fun bounty
`u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c`
(program/v1, opened 15 Dec 2026 07:01 WIB, closes 16 Dec 2026 07:01 WIB).

## What it does

`main.py` (Python, standard library only, no network) writes one short
line of text — a funny reason for running late today — to `entry.txt`
in the output directory. The line stands alone: a quick visit to
grandmother to decline lunch somehow ends with soup, a haircut, and a
fiancée, with the punchline as the final word.

## How to run

```sh
python3 main.py
```

The output directory is `$MAKEFUN_OUTPUT_DIR` if that environment
variable is set, otherwise `/output`. The directory is created if it
does not exist. The written `entry.txt` is chmodded to `0644`; the
output directory itself is never chmodded.

For a local test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/funniest-reason-test python3 main.py
cat /tmp/funniest-reason-test/entry.txt
```

## The gate

Before writing, `main.py` self-validates the entry line:

- UTF-8 encodable
- 1–200 characters
- a single line (no newline characters)
- not whitespace-only

If validation fails, the program raises an error and writes nothing.
