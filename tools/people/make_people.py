"""Writes people as .person files. person_model.gd in the game explains the format.

    python3 make_people.py <raw.pkl> <people.mjs> <output folder> <name,name> <triangles> <light triangles>
"""
import gzip
import pathlib
import pickle
import re
import struct
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

BONES = ["root", "spine", "head", "pup", "lid", "brow", "jaw", "aL", "fL", "aR", "fR", "tL", "sL", "tR", "sR"]
SLIM = pathlib.Path(__file__).resolve().parent / "slim"
# Bytes of one corner of the body.
POINT = 18


def read_indices(raw, start, count):
    """Each index is the difference from the one before. Its four bytes lie in four rows."""
    found, last = [], 0
    for i in range(start, start + count):
        last = (last + (raw[i] | raw[i + count] << 8 | raw[i + 2 * count] << 16 | raw[i + 3 * count] << 24)) & 0xFFFFFFFF
        found.append(last)
    return found


def height(name, specs):
    line = re.search(rf"^\s*{name}: \{{(.*)\}}", specs, re.MULTILINE).group(1)
    found = re.search(r"\bh: ([\d.]+)", line)
    return float(found.group(1)) if found else 1.0


def slim(points, count, indices, triangles, light_triangles):
    """Returns the body with fewer triangles, and what the slimmer said."""
    with tempfile.TemporaryDirectory() as folder:
        before, after = pathlib.Path(folder, "before"), pathlib.Path(folder, "after")
        before.write_bytes(struct.pack("<II", count, len(indices)) + points + struct.pack(f"<{len(indices)}I", *indices))
        done = subprocess.run([SLIM, before, after, triangles, ".35", light_triangles], capture_output=True, text=True, check=True)
        return after.read_bytes(), done.stdout.strip()


def make(name, person, raw, specs, folder, triangles, light_triangles):
    end = person["a"] + person["n"] * POINT
    indices = read_indices(raw, end, person["i"])
    assert max(indices) < person["n"]
    slimmed, said = slim(raw[person["a"]:end], person["n"], indices, triangles, light_triangles)
    count, fine, light_count, light = struct.unpack("<4I", slimmed[:16])
    assert count < 65536
    points, rest = slimmed[16:16 + count * POINT], slimmed[16 + count * POINT:]
    corners = struct.unpack(f"<{light + fine}I", rest)
    # Godot turns triangles the other way round.
    turned = [corners[i + step] for i in range(0, len(corners), 3) for step in (0, 2, 1)]
    joints = [number for bone in BONES for number in person["J"][bone]]
    body = b"HKP1" + struct.pack("<4If", light_count, light, count, fine, height(name, specs))
    body += struct.pack("<45f", *joints) + points + struct.pack(f"<{len(turned)}H", *turned)
    packed = gzip.compress(body, 9, mtime=0)
    (folder / f"{name}.person").write_bytes(packed)
    return f"{name}: {said}, {len(packed) // 1024} KB"


def main():
    raw_file, specs_file, output, names, triangles, light_triangles = sys.argv[1:]
    people, raw = pickle.loads(pathlib.Path(raw_file).read_bytes())
    specs = pathlib.Path(specs_file).read_text()
    folder = pathlib.Path(output)
    folder.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(6) as pool:
        for line in pool.map(lambda name: make(name, people[name], raw, specs, folder, triangles, light_triangles), names.split(",")):
            print(line)


if __name__ == "__main__":
    main()
