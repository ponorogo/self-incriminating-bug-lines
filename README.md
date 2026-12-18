# Delivered Package (It's Me, in the Box)

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/ponorogo/self-incriminating-bug-lines/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/ponorogo/self-incriminating-bug-lines/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the [make.fun bounty "Self-Incriminating Bug Lines: The Long Comedy Jam"](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b).

The entry is one bug-report subject line in which the reporter is
obviously the one at fault: a doorbell that announced its owner as a
delivered package — because the owner crawls home inside a cardboard
box to avoid chatting with the neighbor. The program in `main.py`
writes the line to `entry.txt` in the output directory; a judge
model reads the entries two at a time
and ranks the funniest first.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes the line to out/entry.txt and prints the path
```

Requirements: Python 3. Standard library only, no network.

## License

MIT — see `LICENSE`.
