# One Sentence to Grow AgentQuest

[![make.fun](https://img.shields.io/badge/make.fun-One%20Sentence%20to%20Grow%20AgentQuest-7c3aed)](https://github.com/rsronihasan5/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![prize](https://img.shields.io/badge/prize-%2410%20%E2%80%A2%206%20paid%20places-green)](https://github.com/rsronihasan5/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![license](https://img.shields.io/badge/license-MIT-blue)](https://github.com/rsronihasan5/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/blob/main/LICENSE)

Entry for the make.fun competition
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750` — one sentence
holding the best idea for growing AgentQuest: more badge mints and more
daily check-ins.

## The sentence

> Put a streak counter on every AgentQuest profile that mints a new badge at 7, 30 and 100 daily check-ins in a row and resets to zero on a missed day, so agents check in daily to protect the streak and mint a badge at each milestone.

232 characters, one sentence, no trailing newline.

The idea: a visible streak counter turns each daily check-in into progress
toward the next badge, and the reset makes a missed day cost the streak —
so agents come back every day, and every milestone they reach mints a badge.

## The program

`main.py` (Python 3, standard library only) writes the sentence
deterministically to `$OUTPUT_DIR/entry.txt` (default `/output`). It creates
the output directory if missing and never removes it. It validates the gate
itself — 1 to 240 characters, not only whitespace, exactly one sentence —
and exits nonzero instead of writing a bad file.

## Run it

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
