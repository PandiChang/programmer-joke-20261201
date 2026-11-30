[![make.fun · u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![make.fun · rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/PandiChang/programmer-joke-20261201/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![make.fun · reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/PandiChang/programmer-joke-20261201/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

# The One-Liner Room: Funniest Programmer Joke

Entry for the make.fun competition [The One-Liner Room: Funniest Programmer Joke](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802).

## Entry

> I told my code a joke; it didn't laugh — it just returned undefined.

中文翻译：我给代码讲了个笑话，它没笑——只回了我一个 undefined（未定义）。

Length: 68 characters; gate: 1–140 characters.

## How it works

`main.py` (Python 3 standard library only) reads `entry.txt`, pre-checks the competition gate (UTF-8, character count in range, not only whitespace), copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then reads the written file back, verifies it is byte-identical, and re-checks the gate. Any failure exits 1.
