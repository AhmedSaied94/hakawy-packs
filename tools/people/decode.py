"""Takes the sculpted people out of the first game's people.js, without running it.

    python3 decode.py <people.js> <raw.pkl>
"""
import base64
import json
import pathlib
import pickle
import re
import sys
import zlib

START = "PEOPLE={m:"

text = pathlib.Path(sys.argv[1]).read_text()
start = text.index(START) + len(START)
people, length = json.JSONDecoder().raw_decode(text[start:])
packed = re.match(r',z:"([^"]+)"', text[start + length:]).group(1)
raw = zlib.decompress(base64.b64decode(packed), -15)
pathlib.Path(sys.argv[2]).write_bytes(pickle.dumps((people, raw)))
print(len(people), "people, raw MB", round(len(raw) / 1e6, 1))
for name, person in people.items():
    print(name, person["n"], person["i"] // 3, sorted(set(person) - {"a", "n", "i", "J", "sx"}))
