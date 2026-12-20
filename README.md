# Fastest Run-Length Encoder

Run-length encodes one line of lowercase letters (aaabbc -> a3b2c1) in a single tight pass over the input bytes: a prebuilt letter+digit pair table covers runs under 10 with one bytearray extend, longer runs format their count. No regex, no decoding, no imports beyond os.

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/viseweb3/rle-makefun-20261221/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/viseweb3/rle-makefun-20261221/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

## Run

```bash
python3 main.py
```

Reads the only file in `/input` and writes the encoding to the matching `/output/<id>.out`. Verified on the public examples, a 900,000-letter single run, and random 300,000-letter lines against a reference encoder.
