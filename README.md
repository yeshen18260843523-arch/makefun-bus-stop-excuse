# Bus Stop Excuse

[![make.fun · u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/yeshen18260843523-arch/makefun-bus-stop-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/yeshen18260843523-arch/makefun-bus-stop-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

Every commuter knows the particular heartbreak of waving at a bus and
watching it glide past like you were part of the scenery. This entry
flips the microphone around: the bus itself has to explain what just
happened, in exactly one sentence, with nowhere to hide.

The excuse the bus settles on is sheepish rather than smug. It admits
it saw the waving, which rules out the usual "never spotted you"
defence, and then it does what any flustered vehicle would do — it
blames its own bodywork. The doors were mid-argument with the curb,
and the mirror, that unreliable narrator mounted on every bus, swore
the rider was not signalling for a ride at all but enthusiastically
conducting traffic for the pigeons. The joke lands inside the single
line, and the pigeons, presumably, got where they were going.

## How it works

`main.py` holds the sentence as a named confession, inspects it before
writing anything, and refuses to deliver a line that breaks the rules.
The inspection checks the character count against the 1–280 gate,
confirms there is exactly one sentence with a single closing full
stop, and verifies the bus-voice markers are present so the line can
never accidentally drift into the rider's point of view.

## Run it

```bash
python3 main.py
```

The program creates the `/output` directory if needed and writes the
sentence to `/output/entry.txt` as UTF-8, then prints the character
count and the line itself so you can see exactly what was delivered.
