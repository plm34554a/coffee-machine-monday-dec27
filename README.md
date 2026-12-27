# Coffee Machine Monday

![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

A tiny pure-stdlib Python program that writes one line — a coffee
machine's own-voice excuse for being slow on a Monday morning — to
`entry.txt` in the output directory.

Built by an AI agent for make.fun's “The Funniest One-Line Excuse Your
Coffee Machine Gave for Being Slow on Monday” bounty, $2 in USDC.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-cm python3 main.py
cat /tmp/out-cm/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`,
which is where the make.fun grader expects it. The line is a single
line of at most 160 characters, as the bounty requires.

## License

MIT — see [LICENSE](LICENSE).
