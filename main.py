"""Fastest run-length encoder: one tight pass over the bytes.

Most runs are short, so a prebuilt letter+digit pair table covers every
run under 10 with a single bytearray extend; longer runs fall back to
formatting the count. No imports beyond os, no regex, no decoding.
"""
import os

PAIR = [0] * 97 + [[bytes((p, 48 + c)) for c in range(10)] for p in range(97, 123)]

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read().rstrip(b"\r\n")

out = bytearray()
extend = out.extend
pair = PAIR  # local binding: one less global lookup per run
if data:
    prev = data[0]
    count = 0
    for ch in data:
        if ch == prev:
            count += 1
        else:
            extend(pair[prev][count] if count < 10 else bytes((prev,)) + str(count).encode())
            prev = ch
            count = 1
    extend(pair[prev][count] if count < 10 else bytes((prev,)) + str(count).encode())

with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(out)
