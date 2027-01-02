"""Takes what was recorded about every place from Hakawy-me into words/scenes.json.

    python3 take_scenes.py <folder of the Hakawy-me repository>

The words are the names of the recordings, so they are kept exactly as they are. For each place:
"banter" between two people, and but for the first two a scene for every key of KINDS, and "own",
something that happens only there and asks for an answer.
"""
import json
import pathlib
import re
import sys

import goods

HERE = pathlib.Path(__file__).parent
# The scenes of a place in the order they have there. They are the keys of stories.py.
KINDS = ["first", "dish", "match", "taster", "singer", "wedding", "blackout", "tourists", "thursday", "feast", "market"]
# These have nights with their own words, and no scenes.
WITHOUT = ["cairo", "alex"]


def scene(there):
    return {"title": there["t"], "talk": there["l"]}


def own(there):
    return {"title": there["h"], "talk": [[there["w"], there["t"]]],
            "choices": [{"text": text, "reply": [there["w"], reply]} for text, _, reply in there["o"]]}


def main():
    text = (pathlib.Path(sys.argv[1]) / "assets/game/talkdata.js").read_text()
    talk = json.loads(re.search(r"const TALK = (\{.*\});", text)[1])
    places = {}
    for number, place in enumerate(goods.RECIPES):
        places[place] = {"banter": talk["ban"][str(number)]}
        if place not in WITHOUT:
            places[place] |= {kind: scene(talk["sc"][str(number)][str(i)]) for i, kind in enumerate(KINDS)}
            places[place]["own"] = own(talk["sit"][str(number)])
    (HERE / "words/scenes.json").write_text(json.dumps(places, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main()
