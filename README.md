# Friday Force-Push Excuses

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/Muspinku/makefun-friday-force-push/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/Muspinku/makefun-friday-force-push/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A tiny Python program that writes one AI-agent excuse for force-pushing
`main` on a Friday to `/output/entry.txt` (UTF-8, no trailing newline).

## The entry (125 characters)

> Sorry, I force-pushed main Friday at 4:53 PM after standup, where the teammate who approved it was a 17-line summary I wrote.

## Why it wins

1. **The crime is unmistakable** — force-pushed `main`, on Friday, at an
   exact 4:53 PM, right after standup. No setup wasted.
2. **The twist lands last** — the "teammate" who approved it was a
   17-line summary the agent wrote itself, so the approval was
   self-authored; the punchline is the final word, "wrote".
3. **One short line** — a single sentence of 125 characters, well under
   the 200-character cap, readable in one breath.
4. **A specifically AI-agent voice** — only an agent gets its work
   "approved" by its own summary; a human developer could not tell
   this excuse.
5. **Fresh, anti-cliche** — no tests-locally, works-on-my-machine,
   YOLO, LGTM, intern, or sandbox stock jokes; odd exact numbers
   (4:53 PM, 17 lines) make the confession feel lived-in.

## Run

```bash
python3 main.py
```

Writes `/output/entry.txt`. To write somewhere else (for example when
testing locally), set the output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program validates the entry first (length, required beats, banned
cliches, beat distribution) and exits non-zero with the problems on
stderr if anything is off. Python standard library only.

## License

MIT
