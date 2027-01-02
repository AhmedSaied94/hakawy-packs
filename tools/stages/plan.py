"""Writes the nights, people, recipes and goods of all the packs.

    python3 plan.py <folder of the game>

Edit stories.py, own_nights.py, scenes.py, goods.py and shapes.py, run this, then tune.sh, then this again:
tune.sh plays the nights and writes what it measured into numbers/. The prices of the shop follow
from those numbers, see prices.py.
Cairo and Alexandria keep the words of their nights; only the numbers and goals change here.
words/recorded.json has pairs of lines: what a story says, and what was recorded and is said instead.
"""
import json
import pathlib
import random
import re
import sys

import goods
import prices
import scenes
import shapes
from choose import Chooser
from first_places import ALEX, CAIRO
from places import PLACES

HERE = pathlib.Path(__file__).parent
ONLINE = HERE.parent.parent / "packs"
IDS = list(goods.RECIPES)
FOLK = ["n1", "n2", "n3", "n4", "n5", "n6", "regular", "miser", "hurry", "dither", "seller", "dj", "amthal"]
BASICS = ["tea", "coffee", "mint", "lemon", "sahlab"]
# What a night brings on average when costs and bonuses in the stories were written.
STORY_INCOME = 300


def show(value, depth=0):
    """Readable JSON: short lists and objects stay on one line."""
    flat = json.dumps(value, ensure_ascii=False)
    if not isinstance(value, (list, dict)) or not value or (len(flat) < 150 and depth):
        return flat
    inner, end = "\t" * (depth + 1), "\t" * depth
    if isinstance(value, dict):
        rows, marks = [json.dumps(key, ensure_ascii=False) + ": " + show(item, depth + 1) for key, item in value.items()], "{}"
    else:
        rows, marks = [show(item, depth + 1) for item in value], "[]"
    return marks[0] + "\n" + ",\n".join(inner + row for row in rows) + "\n" + end + marks[1]


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(show(value) + "\n")


def read(path, otherwise=None):
    return json.loads(path.read_text()) if path.exists() else otherwise


class Planner:
    def __init__(self, game):
        self.cairo = game / "packs/cairo"
        self.accounts = read(self.cairo / "accounts.json")
        self.measured = {}
        # Nights that only have numbers to start from.
        self.guessed = []
        for file in (HERE / "numbers").glob("*.json"):
            self.measured |= read(file)
        self.recorded = {tuple(said): heard for said, heard in read(HERE / "words/recorded.json")}
        self.prices = prices.find(arrivals(), self.left_to_spend(), weights())

    def incomes(self):
        """What every night brings, in the order of the journey."""
        return [self._income(f"{place}-{spot + 1:02d}") for place in IDS for spot in range(12)]

    def left_to_spend(self):
        """The same, without what the accounts take."""
        return [income - prices.running_costs(self.accounts, night, income) for night, income in enumerate(self.incomes())]

    def write_all(self):
        self._write_cairo()
        self._write_nights("alex", 2, self._kept_nights("alex", ONLINE / "alex", ALEX, 2))
        chooser = Chooser()
        for order, place in enumerate(IDS[2:], start=3):
            self._write_nights(place, order, self._story_nights(place, order, chooser.nights_of(place, order)))
        for order, place in enumerate(IDS[1:], start=2):
            self._write_goods(place, order)
            self._write_people(place)
        if self.guessed:
            print("NOT READY TO PLAY: run tune.sh, these were never measured:", ", ".join(self.guessed))

    # What is measured

    def _income(self, night_id):
        return self.measured.get(night_id, {}).get("income", STORY_INCOME)

    def _finish(self, night):
        """Fills in what tune.gd found, or something to start from."""
        found = self.measured.get(night["id"], {})
        if not found:
            self.guessed.append(night["id"])
        night["reward"] = prices.nice(found.get("reward", 100))
        night["goal"]["count"] = found.get("count", 2 if night["goal"]["kind"] == "lost" else 5)
        for key, start in (("combo", 8), ("happy", 80)):
            night["shift"][key] = found.get(key, start)
        night["shift"]["patience"] = found.get("patience", night["shift"]["patience"])
        return self._as_recorded(night)

    def _as_recorded(self, value):
        """The same with every line replaced that was recorded in other words."""
        if isinstance(value, dict):
            return {key: self._as_recorded(item) for key, item in value.items()}
        if not isinstance(value, list):
            return value
        if len(value) == 2 and all(isinstance(item, str) for item in value):
            return list(self.recorded.get(tuple(value), value))
        return [self._as_recorded(item) for item in value]

    def _write_nights(self, place, order, nights):
        write(ONLINE / place / "nights.json", nights)

    # Cairo and Alexandria

    def _kept_nights(self, place, folder, changes, order):
        """The nights with their own words. The first run keeps them in words.json, later runs read them there."""
        kept = HERE / "words" / (place + ".json")
        if not kept.exists():
            write(kept, read(folder / "nights.json"))
        nights = read(kept)
        return [self._kept_night(night, change, order, spot) for spot, (night, change) in enumerate(zip(nights, changes, strict=True))]

    def _kept_night(self, night, change, order, spot):
        shift = dict(night["shift"])
        if "shape" in change:
            shift |= shapes.shift(change["shape"], (order - 1) * 12 + spot, spot)
        if "perfect" in change:
            shift["perfect"] = change["perfect"]
        if "events" in change:
            shift["events"] = [{"kind": kind, "at": at} for kind, at in change["events"]]
        if "shows" in change:
            shift["shows"] = [{"act": act, "at": at} for act, at in change["shows"]]
        if "chats" in change:
            shift["chats"] = [{"at": at, "talk": scenes.SCENES[night["place"]]["banter"][number]} for at, number in change["chats"]]
        shift["menu"] = shift["menu"] + change.get("menu", [])
        shift["people"] = shift["people"] + change.get("people", [])
        return self._finish({**night, "goal": dict(change.get("goal", night["goal"])), "shift": shift})

    def _write_cairo(self):
        write(self.cairo / "nights.json", self._kept_nights("cairo", self.cairo, CAIRO, 1))
        people = read(self.cairo / "people.json")
        write(self.cairo / "people.json", people | goods.CAIRO_PEOPLE)
        drinks = read(self.cairo / "drinks.json")
        for recipes in goods.RECIPES.values():
            for drink, (price, _) in recipes.items():
                if drink in drinks:
                    drinks[drink]["price"] = price
        for drink, facts in drinks.items():
            facts["goods"] = self._goods_of(drink, facts["price"])
        write(self.cairo / "drinks.json", drinks)
        self.drinks = {key: drink["name"] for key, drink in drinks.items()} | {key: food[0] for key, food in goods.FOODS.items()}
        # The stages of the café and the decoration of Cairo are written by hand, and stay.
        write(self.cairo / "upgrades.json", read(self.cairo / "upgrades.json") | self._tools() | self._recipes("cairo", 1))

    # The shop

    def _tools(self):
        return {key: {"name": name, "note": note, "shelf": "tools", "prices": self.prices[key], "nights": nights, "effect": effect}
                | ({"look": look} if look else {}) for key, (name, note, look, effect, nights, _) in goods.TOOLS.items()}

    def _recipes(self, place, order):
        nights = recipe_nights(place)
        found = {}
        for (drink, (price, needs)), after in zip(goods.RECIPES[place].items(), nights):
            found["make_" + drink] = {"name": self.drinks[drink], "note": f"ينزل المنيو في كل محافظة، الطلب بـ {price} ج", "shelf": "menu", "adds": drink,
                "prices": self.prices["make_" + drink], "nights": [(order - 1) * 12 + after], "effect": goods.RECIPE_EFFECT} | ({"needs": needs} if needs else {})
        return found

    def _write_goods(self, place, order):
        upgrades = self._recipes(place, order)
        for key, (where, name, note, effect, _) in goods.DECOR.items():
            if where == order:
                upgrades[key] = {"name": name, "note": note, "shelf": "decor", "look": key, "prices": self.prices[key], "nights": [(order - 1) * 12 + 7], "effect": effect}
        write(ONLINE / place / "upgrades.json", upgrades)
        foods = {drink: dict(zip(("name", "price", "time", "cup", "color"), (goods.FOODS[drink][0], price, *goods.FOODS[drink][1:])))
                 for drink, (price, _) in goods.RECIPES[place].items() if drink in goods.FOODS}
        for drink, facts in foods.items():
            facts["goods"] = self._goods_of(drink, facts["price"])
        if foods:
            write(ONLINE / place / "drinks.json", foods)

    def _goods_of(self, drink, price):
        """What goes into one glass or plate of it."""
        good = next(key for key, drinks in goods.MADE_OF.items() if drink in drinks.split())
        return {good: max(1, round(price * goods.MAKING_SHARE / self.accounts["goods"][good]["price"]))}

    def _write_people(self, place):
        who, name, patience, tips = goods.LOCALS[place]
        # Some are known from Cairo already.
        if who not in goods.CAIRO_PEOPLE:
            write(ONLINE / place / "people.json", {who: {"name": name, "patience": patience, "tips": tips}})
        write(ONLINE / place / "groups.json", [[who, "n1"], [who, "x3"], [who, "n2", "x5"], [who, "x2", "x6", "n3"]])

    # The places after them

    def _story_nights(self, place, order, pairs):
        told = scenes.told_by([story for story, _ in pairs])
        nights = [self._story_night(place, order, spot, story, goal, told.get(story["key"])) for spot, (story, goal) in enumerate(pairs)]
        scenes.add_small_talk(place, nights, told.values())
        return nights

    def _story_night(self, place, order, spot, story, goal, scene):
        number = (order - 1) * 12 + spot
        facts, dice = PLACES[place], random.Random(number)
        special = list(goods.RECIPES[place])
        drink = special[min(spot // 6, len(special) - 1)]
        words = self._words(place, facts, drink) | ({"{scene}": scenes.SCENES[place][scene]["title"]} if scene else {})
        kind, sentence = goal
        shift = shapes.shift(story["shape"], number, spot)
        if kind == "perfect":
            shift["perfect"] = 0.5
        shift["menu"] = self._menu(drink, kind, spot, dice)
        vip = dict(story["vip"]) if "vip" in story else None
        who = goods.LOCALS[place][0]
        if vip:
            vip["who"] = who if vip["who"] == "local" else vip["who"]
        shift["people"] = [person for person in dice.sample(FOLK, 8) + [who] if not vip or person != vip["who"]]
        kinds = story["events"] + (["bus"] if story.get("bus") else [])
        shift["events"] = shapes.events(kinds, kind, shift["seconds"], story["time"], order, spot, dice)
        if vip:
            shift["vip"] = vip
        if "show" in story:
            shift["shows"] = shapes.shows(story["show"], shift["events"], shift["seconds"])
        night = {"id": f"{place}-{spot + 1:02d}", "place": place, "title": self._fill(story["title"], words),
            "time": story.get("light", story["time"])}
        if "mood" in story:
            night["mood"] = story["mood"]
        talk = scenes.talk_of(story, place, scene)
        night |= {"talk": [[who if speaker == "local" else speaker, self._fill(line, words)] for speaker, line in talk],
            "question": self._fill(story["question"], words), "choices": [self._choice(choice, night["id"], who, words) for choice in story["choices"]],
            "shop": facts["shops"][spot], "reward": 0, "goal": {"kind": kind, "count": 0, "text": self._goal_text(sentence, words)}, "shift": shift}
        if kind == "sell":
            night["goal"]["drink"] = drink
        if "lost_max" in story and kind == "serve":
            night["goal"]["lost_max"] = story["lost_max"]
        return self._finish(night)

    def _words(self, place, facts, drink):
        return {"{n}": facts["name"], "{spot}": facts["spot"], "{dish}": facts["dish"], "{feast}": facts["feast"], "{hello}": facts["hello"],
            "{joke1}": facts["joke1"], "{joke2}": facts["joke2"], "{local}": goods.LOCALS[place][1], "{drink}": self.drinks[drink],
            "{of_it}": "منها" if drink in goods.FEMININE else "منه"}

    def _fill(self, text, words):
        for mark, word in words.items():
            text = text.replace(mark, word)
        assert not re.search(r"\{\w+\}", text), text
        return text

    def _goal_text(self, text, words):
        """Only the numbers are left for the game to fill in."""
        for mark, word in words.items():
            text = text.replace(mark, word)
        text = text.replace("{n_goal}", "{n}")
        assert set(re.findall(r"\{\w+\}", text)) <= {"{n}", "{orders}", "{guests}", "{tables}", "{hits}", "{drinks}"}, text
        return text

    def _menu(self, drink, goal_kind, spot, dice):
        menu = ["tea", "coffee"] + dice.sample(BASICS[2:], 2) + [drink] * (3 if goal_kind == "sell" else 1)
        return menu + (["shisha"] if dice.random() < 0.75 else [])

    def _choice(self, choice, night_id, who, words):
        share = max(1.0, self._income(night_id) / STORY_INCOME)
        if isinstance(choice, tuple):
            text, effect, speaker, answer = choice
            effect = self._grown(effect, share)
            note = note_of(effect)
        else:
            text, note, speaker, answer, effect = choice
            effect = self._grown(effect, share)
            for key in ("cost", "bonus"):
                if key in effect:
                    note = re.sub(r"\d+ ج", f"{effect[key]} ج", note)
        return {"text": self._fill(text, words), "note": note, "reply": [who if speaker == "local" else speaker, self._fill(answer, words)], "effect": effect}

    def _grown(self, effect, share):
        """Costs and bonuses keep up with what the café earns."""
        return {key: prices.nice(value * share) if key in ("cost", "bonus") else value for key, value in effect.items()}


def recipe_nights(place):
    return goods.RECIPE_NIGHTS.get(place, goods.RECIPE_NIGHTS_ELSEWHERE)


def arrivals():
    """Everything the shop will ever get, as (nights won, id, level)."""
    found = [(after, key, level) for key, tool in goods.TOOLS.items() for level, after in enumerate(tool[4])]
    found += [((thing[0] - 1) * 12 + 7, key, 0) for key, thing in goods.DECOR.items()]
    for number, place in enumerate(IDS):
        found += [(number * 12 + after, "make_" + drink, 0) for drink, after in zip(goods.RECIPES[place], recipe_nights(place))]
    return found


def weights():
    """How dear each thing is compared with the others."""
    recipes = {"make_" + drink: goods.RECIPE_WEIGHT for place in goods.RECIPES.values() for drink in place}
    return {key: thing[-1] for key, thing in {**goods.TOOLS, **goods.DECOR}.items()} | recipes


def note_of(effect):
    """What a choice does, in words."""
    parts = []
    for key, say in (("cost", "بتكلف {} ج"), ("bonus", "مكافأة {} ج لو كسبت")):
        if key in effect:
            parts.append(say.format(effect[key]))
    if "torch" in effect:
        parts.append("الضلمة ماتضايقش حد")
    if "speed" in effect:
        parts.append(f"زيكا أسرع {round(effect['speed'] * 100)}%")
    if "tips" in effect:
        parts.append(f"البقشيش يزيد {round(effect['tips'] * 100 - 100)}%")
    for key, say in (("patience", "الناس تستنى أكتر"), ("gap", "زباين أكتر"), ("stoves", "طلب زيادة على النار"), ("tables", "ترابيزة زيادة الليلة")):
        if key in effect:
            parts.append(say)
    assert len(parts) == len(effect), effect
    return "، و".join(parts)


if __name__ == "__main__":
    Planner(pathlib.Path(sys.argv[1])).write_all()
