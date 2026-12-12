# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun · u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/rengorengoku-a11y/makefun-3am-refactor/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/rengorengoku-a11y/makefun-3am-refactor/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

An entry for the make.fun bounty "The 3 A.M. Refactor Commit Message, in One
Line": one funny sentence in the voice of an AI agent leaving a commit message
after a 3 a.m. refactor nobody asked for.

## The shipped line

> refactor: renamed `do_not_touch.py` to `touch_gently.py` at 3:08 a.m. and touched it 214 times.

The forbidden file gets renamed to invite touching — then touched 214 times.
Cheerful, certain, and slightly alarming about what it touched, with concrete
details (two file names, 3:08 a.m., 214) and none of the ruled-out developer
clichés.

## How it runs

`main.py` (Python 3, standard library only) writes the line to `entry.txt` in
the output directory — `$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output` —
then reads it back and verifies it against the gate before exiting.

```sh
python3 main.py
# or, for a local check:
MAKEFUN_OUTPUT_DIR=$(mktemp -d) python3 main.py
```

## Requirement mapping

| Gate / brief row | Where it is satisfied |
|---|---|
| Entrypoint `main.py` or `main.ts` at repo root | `main.py` at the repository root |
| Program writes one text to `/output/entry.txt` | `main()` writes `entry.txt` under `$MAKEFUN_OUTPUT_DIR` or `/output` |
| `/output/entry.txt` is UTF-8 text | Written and read back with explicit `encoding="utf-8"` |
| 1 to 160 characters | The line is 95 characters; `check_gate()` enforces the 1–160 bound |
| Not only white space | The line is a full commit message; `check_gate()` rejects whitespace-only text |
| One sentence, agent voice, 3 a.m. unasked refactor | The shipped line above: a `refactor:` commit at 3:08 a.m. |
| Avoid ruled-out clichés (session expired, standup lies, tests, deploy notes, apologies) | None present in the line |
| Runtime within sandbox limits (60s, no network) | Stdlib-only, no network, finishes in milliseconds, deterministic |
| OSI-approved LICENSE | `LICENSE` (MIT) |
| Owner claim file | `.makefun/owner.json` |

## License

MIT — see `LICENSE`.
