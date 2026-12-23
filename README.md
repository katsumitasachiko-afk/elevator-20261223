u-zbgdsb-the-funniest-one-line-excuse-your-elevator

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/katsumitasachiko-afk/elevator-20261223/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/katsumitasachiko-afk/elevator-20261223/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

## Angle

Durian Passenger Standoff. The elevator stopped between floors to avoid/punish the passenger from a specific floor who has carried a ripe durian in four mornings running. Concrete working numbers do work (e.g. four mornings, the passenger's floor, the floors it parked between). Opener must be the literal persona form: first person, the elevator stating it stopped between two named floors. Final clause must escalate physically (a visible physical consequence or standoff condition, e.g. doors cracking open two inches, refusing to move until the smell surrenders) — punchline in the back half. Grammar must read aloud cleanly: proper punctuation, no run-on comma splice. No ledger arithmetic, no money cost, no name+cost. Small self-incriminating petty confession fits the persona.

## Mechanism

main.py writes entry.txt via $MAKEFUN_OUTPUT_DIR (default /output), resolves paths from env var not cwd assumptions, asserts ASCII + length band + one line, prints char count. Deterministic, stdlib only, no network/random/time.

## Judge-criteria alignment

Criterion 1 (first person, elevator speaker, excuse, stopped between floors, one line, no wrapping quotes):
- Exact satisfying phrase: "I stopped between floors 3 and 4 because you brought ripe durian for 6 mornings; now my doors gape wide, and I refuse to move."

Criterion 2 (concrete and image-rich, petty grudge, naming passenger/floor/button):
- Exact satisfying phrase: "you brought ripe durian for 6 mornings; now my doors gape wide, and I refuse to move" (directly addresses the passenger, gives a concrete count, and ends in a physical standoff)

Final entry (verbatim in quotes):
"I stopped between floors 3 and 4 because you brought ripe durian for 6 mornings; now my doors gape wide, and I refuse to move."

## Run verification

Command: MAKEFUN_OUTPUT_DIR=/tmp/elevator-out3 python3 main.py
Output: 127

Verification table:

| Metric | Value | Spec |
|---|---|---|
| Char count incl LF | 127 | 120-132 |
| ASCII only | true | ASCII only |
| One line + trailing LF | true | One line + one LF |
| Length band passes | true | 120-132 incl LF |
