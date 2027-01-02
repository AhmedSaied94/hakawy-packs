"""What was recorded about each place, and which night says it.

A scene opens the night of the story it belongs to. What no night tells is small talk: two people
say it to each other while the café is open, in a night that suits it.
"""
from functools import cache

from own_nights import NIGHTS, SCENES
from stories import SCENE

# When a scene is likely: the time of day, an event that goes with it, and the mood.
SUITS = {
    "dish": ("day", "cat", None), "match": ("night", "ball", None), "taster": ("day", None, None), "singer": ("night", None, "party"),
    "wedding": ("night", "drum", "party"), "blackout": ("night", "dark", "dark"), "tourists": ("day", "bus", None),
    "thursday": ("night", None, None), "feast": ("night", "drum", "party"), "market": ("day", "goat", None), "banter": (None, None, None),
}
STAFF = {"boss", "waiter", "coal"}
# In a night with their event these come after it, and not before.
AFTERWARDS = {"match", "blackout", "tourists"}
# First everybody has something to say about the event.
AFTER_EVENT = 6
# The others may start from this part of the night, when the first guests have their drinks. The
# game waits for a quiet moment that is long enough, so the earlier the better.
EARLIEST = 0.2
# A night that is shorter than this hardly has such a moment.
SHORT_NIGHT = 70
# Their match is a race of camels, and nobody scores.
LEFT_OUT = {"north_sinai": ["أنا والشبشب جاهزين. لو جه جون، امسكوا الترابيزات!"]}


def told_by(stories):
    """The scene of every story that has one. Whoever can choose takes what is left."""
    found = {}
    for story in sorted((story for story in stories if "scene" in story), key=lambda story: len(story["scene"])):
        found[story["key"]] = next(kind for kind in story["scene"] if kind not in found.values())
    return found


def talk_of(story, place, kind):
    """The talk of a story, with the lines of its scene in their place."""
    lines = []
    for line in story["talk"]:
        lines += SCENES[place][kind]["talk"] if line == SCENE else [line]
    return [line for line in lines if line[1] not in LEFT_OUT.get(place, [])]


def add_small_talk(place, nights, told):
    """Gives every scene and banter that no night tells to the night it suits best, one for each."""
    left = [(kind, SCENES[place][kind]["talk"]) for kind in SUITS if kind != "banter" and kind not in told]
    left += [("banter", talk) for number, talk in enumerate(SCENES[place]["banter"]) if number != NIGHTS[place].get("banter")]
    # Nobody knows anybody yet in the first night.
    scores = [[_suits(kind, talk, night) for night in nights[1:]] for kind, talk in left]
    for (kind, talk), spot in zip(left, _best_spots(scores)):
        shift = nights[1 + spot]["shift"]
        shift["chats"] = [{"at": _when(kind, shift), "talk": talk}]


def _suits(kind, talk, night):
    time, event, mood = SUITS[kind]
    shift = night["shift"]
    here = STAFF | set(shift["people"]) | {shift.get("vip", {}).get("who")}
    return 3 * (time == night["time"]) + 4 * any(event == one["kind"] for one in shift["events"]) \
        + 2 * (mood is not None and mood == night.get("mood")) + sum(who in here for who, _ in talk) - 4 * (shift["seconds"] < SHORT_NIGHT)


def _best_spots(scores):
    """A different spot for each, so that the sum is the highest."""
    @cache
    def best(number, taken):
        if number == len(scores):
            return 0, ()
        found = []
        for spot, score in enumerate(scores[number]):
            if not taken >> spot & 1:
                rest, spots = best(number + 1, taken | 1 << spot)
                found.append((score + rest, (spot, *spots)))
        return max(found, key=lambda one: one[0])
    return best(0, 0)[1]


def _when(kind, shift):
    after = [event["at"] + AFTER_EVENT for event in shift["events"] if kind in AFTERWARDS and event["kind"] == SUITS[kind][1]]
    return after[0] if after else round(shift["seconds"] * EARLIEST)
