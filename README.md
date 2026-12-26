# TheRedScarfRescue

[![make.fun · u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![rank](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/nonicon/TheRedScarfRescue/rank.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)
[![reward](https://make.fun/badge/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f/nonicon/TheRedScarfRescue/reward.svg)](https://make.fun/bounty/u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-hamster-vs-croissant-the-wordless-rescue-38275c2f)

A wordless comedy picture: a tiny determined hamster in a red rescue
scarf hauling a giant bakery croissant across a cozy kitchen counter
by a rope harness, one foot slipping on flour, crumbs trailing behind
to show how far the rescue has come. No speech, no captions, no
lettering — the strain, the tiny scale and the oversized pastry carry
the whole joke.

## How it runs

The picture ships in this repository as `picture.png` (1024×1024,
under the 1 MiB gate). The entry program copies it to the output
directory as `entry.png`, after checking the PNG header, dimensions
and file size against the gate, and verifies the copy byte for byte:

```sh
python3 main.py            # writes /output/entry.png
OUTPUT_DIR=/tmp/out python3 main.py
```

Standard library only; no network, no third-party packages.

## License

MIT — see `LICENSE`.
