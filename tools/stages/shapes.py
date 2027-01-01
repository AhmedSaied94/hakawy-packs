"""How a night feels, and how that changes on the way from Alexandria to Matruh.

Goals, stars, rewards and prices are not here: tune.gd in the game measures them.
"""
import random

NIGHTS_IN_A_PLACE = 12
LAST_NIGHT = 27 * NIGHTS_IN_A_PLACE - 1

# seconds, then times the usual gap between guests and their usual patience
SHAPES = {
    "normal": dict(seconds=90, gap=1.0, patience=1.0, groups=0.6, rush=True, perfect=0.12),
    "calm": dict(seconds=95, gap=1.2, patience=0.95, groups=0.5, rush=False, perfect=0.2),
    "sprint": dict(seconds=62, gap=0.75, patience=1.0, groups=0.6, rush=False, perfect=0.05),
    "long": dict(seconds=120, gap=1.0, patience=0.95, groups=0.6, rush=True, perfect=0.12),
    "families": dict(seconds=95, gap=1.15, patience=1.1, groups=0.92, rush=False, perfect=0.1),
    "hurry": dict(seconds=85, gap=1.05, patience=0.78, groups=0.4, rush=True, perfect=0.05),
    "craft": dict(seconds=90, gap=1.2, patience=1.1, groups=0.35, rush=False, perfect=0.45),
    "crowd": dict(seconds=100, gap=0.75, patience=1.05, groups=0.72, rush=True, perfect=0.15),
}
GAP = (3.8, 2.4)
# Seconds from the street to the rug before the counter.
WALK_IN = 8
PATIENCE = (0.95, 0.62)

# Events that may come on top of those of the story: first place, times of day.
EXTRA_EVENTS = {
    "cat": (3, ("day", "night")), "ball": (3, ("day", "night")), "dark": (3, ("night",)), "bus": (4, ("day",)), "goat": (6, ("day", "night")),
    "coal": (8, ("day", "night")), "hawi": (10, ("day", "night")), "wind": (13, ("day",)), "inspector": (4, ("day",)),
}


def _between(ends, number):
    share = (number - NIGHTS_IN_A_PLACE) / (LAST_NIGHT - NIGHTS_IN_A_PLACE)
    return ends[0] + (ends[1] - ends[0]) * share


def shift(shape, number, spot):
    """The part of a shift that does not depend on the story."""
    form = SHAPES[shape]
    return {
        "seconds": form["seconds"], "tables": 3 + spot // 4, "gap": round(_between(GAP, number) * form["gap"], 2),
        "patience": round(_between(PATIENCE, number) * form["patience"], 3), "groups": form["groups"], "rush": form["rush"],
        "stoves": 1 + int(shape == "crowd"), "perfect": form["perfect"],
    }


def events(kinds, goal_kind, seconds, time, order, spot, dice: random.Random):
    """Spreads the events of the story over the night, with one or two more in later places."""
    more = int(order >= 6 and spot >= 4) + int(order >= 15 and spot >= 8)
    allowed = [kind for kind, (since, times) in EXTRA_EVENTS.items() if order >= since and time in times and kind not in kinds]
    chosen = list(kinds) + dice.sample(allowed, min(more, len(allowed)))
    if goal_kind == "drum":
        # The drum stays on the counter after its event, so it comes first.
        others = [kind for kind in chosen if kind != "drum"]
        return [{"kind": "drum", "at": 13}] + _spread(others, 26, seconds - 8, dice)
    story, extra = chosen[:len(kinds)], chosen[len(kinds):]
    for kind in extra:
        story.insert(dice.randint(0, len(story)), kind)
    return _spread(story, 8, seconds - 8, dice)


def shows(act, its_events, seconds):
    """Whoever performs is there when the drum begins. Without a drum they come twice."""
    drums = [event["at"] for event in its_events if event["kind"] == "drum"]
    times = [max(2, drums[0] - WALK_IN)] if drums else [3, round(seconds * 0.58)]
    return [{"act": act, "at": at} for at in times]


def _spread(kinds, start, end, dice):
    step = (end - start) / (len(kinds) + 1)
    return [{"kind": kind, "at": round(start + step * (i + 1) + dice.uniform(-0.12, 0.12) * step)} for i, kind in enumerate(kinds)]
