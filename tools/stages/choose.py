"""Chooses the stories of a place, so that nothing comes back too soon."""
import random
from itertools import pairwise

from own_nights import OWN
from stories import FIRST, LAST, MIDDLE

TRIES = 4000
# It hardly ever rains here.
DRY = {"assiut", "sohag", "qena", "luxor", "aswan", "red_sea", "new_valley"}


class Chooser:
    """Remembers what the places before had."""

    def __init__(self):
        self.last_place = {}
        self.last_goal = {}
        self.last_kinds = {}

    def nights_of(self, place, order):
        """Twelve (story, goal) pairs."""
        dice = random.Random(order)
        first, last = FIRST[order % 3], LAST[(order + 1) % 3]
        own = dict(OWN[place], key="own_" + place)
        if own.get("ends"):
            own, last = None, own
        best, least = None, None
        for _ in range(TRIES):
            stories = [first] + self._middle(own, place, order, dice) + [last]
            nights = [(story, dice.choice(story["goals"])) for story in stories]
            cost = self._cost(nights, order)
            if best is None or cost < least:
                best, least = nights, cost
        for story, goal in best:
            self.last_place[story["key"]] = order
            self.last_goal[story["key"]] = goal[0]
        return best

    def _middle(self, own, place, order, dice):
        ready = [story for story in MIDDLE if story.get("since", 0) <= order and not (place in DRY and story.get("mood") == "rain")]
        new = [story for story in ready if story.get("since") == order]
        # Those that were away for longest, with a little luck.
        old = sorted((story for story in ready if story not in new), key=lambda story: self.last_place.get(story["key"], 0) + dice.random() * 1.5)
        chosen = new + old[:(9 if own else 10) - len(new)]
        dice.shuffle(chosen)
        if own:
            chosen.insert(dice.randint(4, 7), own)
        return chosen

    def _cost(self, nights, order):
        kinds = [goal[0] for _, goal in nights]
        shapes = [story["shape"] for story, _ in nights]
        times = [story["time"] for story, _ in nights]
        cost = 100 * sum(a == b for a, b in pairwise(kinds)) + 4 * sum(a == b for a, b in pairwise(shapes))
        cost += 25 * sum(max(0, kinds.count(kind) - 2) for kind in set(kinds)) - 3 * len(set(kinds))
        cost += 3 * sum(a == b == c for a, b, c in zip(times, times[1:], times[2:]))
        cost += 5 * sum(self.last_goal.get(story["key"]) == goal[0] for story, goal in nights)
        cost += 6 * sum(order - self.last_place.get(story["key"], -9) == 1 for story, _ in nights[1:-1])
        # The feast is near the end, and hard kinds do not open a place.
        cost += sum(8 for spot, (story, _) in enumerate(nights) if story["key"] == "feast" and spot < 7)
        return cost + sum(5 for story, _ in nights[1:3] if story["shape"] == "crowd")
