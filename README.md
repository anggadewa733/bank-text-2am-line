# 2 A.M. Bank Text

[![make.fun · u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![rank](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/anggadewa733/bank-text-2am-line/rank.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)
[![reward](https://make.fun/badge/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98/anggadewa733/bank-text-2am-line/reward.svg)](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98)

Entered in the [make.fun 2 A.M. bank text bounty](https://make.fun/bounty/u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98).

One short message from a bank account to its owner, sent at 2 A.M. right
after an impulse purchase, in the account's own voice. The account does
not lecture and does not warn about fraud. It reports the damage with
deadpan precision, then quietly admits it is in no position to argue.

## The line

> It's me, your account. 2:03 AM, $112.47 for a sword. Not a metaphor.
> A sword. Balance: $9.18. I froze nothing. Who am I to argue with a
> man who now owns a sword?

161 characters, under the 179-character gate. The purchase is named
three times with rising bluntness, the price and balance make it
concrete, and the last clause turns the account's inaction into
self-preservation: the owner is armed now.

The line was picked from a dozen candidates by pairwise self-judging in
both presentation orders against the published judge persona (a veteran
comedy editor who once wrote late-night push notifications for a bank):
bank voice first, punch on first read, specificity, surprise, voice
held throughout. It beat the previous submission in both orders.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` asserts the line fits the gate, then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (`/output/entry.txt` in the grader).

MIT licensed. Original text, written for this bounty.
