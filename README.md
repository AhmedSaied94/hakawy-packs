# Hakawy packs

The stages of Hakawy that are not inside the game. The game downloads them in the background.

- `packs/<id>/` is one pack. Cairo (the first 12 nights) ships inside the game, in `godot-test/packs/cairo`.
- The game reads `packs.json` and downloads each pack as `<id>-<version>.zip`.

## Where the nights come from

Nights, recipes, goods and prices of all 27 places are written by `tools/stages`. Do not edit
`nights.json` and `upgrades.json` by hand: the next run would overwrite it.

| File | What |
|------|------|
| `stories.py` | nights that any place can have, and since which place |
| `own_nights.py` | one night for each place that no other place has |
| `scenes.py` | which night tells a recorded scene, and which scenes are small talk |
| `take_scenes.py` | takes the recorded scenes from Hakawy-me into `words/scenes.json` |
| `first_places.py`, `words/` | Cairo and Alexandria, which have their own words |
| `places.py` | name, sight, food and jokes of each place |
| `goods.py` | what the shop sells, where and when it comes, and who lives in each place |
| `shapes.py` | how long, crowded and hurried a night is, and its events |
| `choose.py` | deals the stories out so that nothing comes back too soon |
| `prices.py` | prices that follow from what the nights bring |
| `numbers/` | what the tuner measured: goals, stars, patience, rewards and money |

After a change:

```bash
cd tools/stages && python3 plan.py ../../../godot-test && ./tune.sh ../../../godot-test && python3 plan.py ../../../godot-test
```

`tune.sh` plays every night hundreds of times and takes about ten minutes. Name a few places after
the folder of the game to tune only those.

How often an average player should win a night at once, and how many guests should give up on them,
is in `_wanted_wins` and `_wanted_leavers` in the game's `tools/tune.gd`. Every place starts easy
and ends hard, and every place is a little harder than the one before.

## Change or add a pack

1. Edit the files, or add a folder. The folder's name is the id of the pack.
2. Raise `version` in its `pack.json`. A published version never changes.
3. Build, from the folder of the game:

   ```bash
   godot --headless --path . --script tools/build_packs.gd -- ../hakawy-packs/packs ../hakawy-packs/dist
   ```

   The builder checks every name, number, picture and body, and stops if something is wrong.
4. Try the difficulty, from the same folder:

   ```bash
   godot --headless --path . --script tools/balance.gd -- ../hakawy-packs/packs/alex
   ```

   This plays every night without the shop. To play the whole game from the first night, buying
   things on the way, as a `good`, `middle` or `new` player:

   ```bash
   godot --headless --path . --script tools/balance.gd -- campaign ../hakawy-packs/packs new 1
   ```

   And to hold the big nights as they are after 12 nights, with everything that can be hired, with
   one thing, and with nothing:

   ```bash
   godot --headless --path . --script tools/balance.gd -- parties 12
   ```

5. Commit and push `packs/` and `dist/` together. The game reads `dist/` on the `main` branch, so a
   pack is live as soon as it is pushed. Never delete or replace a zip that was pushed.
   Push to another branch first: the checks on GitHub say if something is wrong.

## What is in a pack

| File | What |
|------|------|
| `pack.json` | `id`, `version`, `title`, and `needs`: other packs with their lowest version |
| `places.json` | places on the map |
| `nights.json` | the nights: talk, choices, goal and shift. The shift may have `shows`: acts that come in and perform in front of the counter, each `at` a second of the night. A guest who has an act of their own performs after their drink in any night. It may also have `chats`: a `talk` of two to four lines that guests say to each other, from a second `at` on, as soon as there is a quiet moment that is long enough. A choice may have `later`: after this many `nights`, somebody comes back to it with their `talk`, and brings or takes `money`, `fame` and guests (`street`, where less than nothing is good for the player) |
| `people.json`, `groups.json` | new people, and who comes together |
| `drinks.json` | new drinks. `cup` is `glass`, `tall`, `cup`, `mug`, `shisha`, `plate`, `slice` or `bowl`; `color` is like `a8380e`; `goods` is what one of it is made of, such as `{"tea": 1, "milk": 1}` with names from `accounts.json` |
| `upgrades.json` | things for the shop: `name`, `note`, a price for each level, the `effect` of one level, and `look` if it can be seen in the café. `nights` says how many nights must be won before each level, `shelf` is `tools`, `menu` or `decor`, `adds` is a drink that guests order everywhere from then on, and `needs` are other things that must be bought first |
| `things.json` | decoration for the café: where each piece stands and the simple shapes it is made of |
| `moves.json` | what the rival across the street does `after` so many won nights: `talk`, a `question` and two or three `choices`. An answer brings `money`, `fame` and `street` at once, and may have a `later` too. One answer must cost nothing |
| `parties.json` | big nights: whoever books the whole café for one evening. `talk`, a `question` with the details nobody says, and the answers to `yes`, `more`, `less` and `no`; the `price`, and what `each_night` adds to it; `picks`, the acts that can be hired, and the one they `loves`; the `banner` and four `colors`; the `hosts` and the `stand` on the stage, in metres from its middle with the guests at +z; the `moment` everybody waits for, a `beat` to hit or things to `touch_all`; and how it ends, `happy` or `sad` |
| `acts.json` | who or what can be hired for a big night: the `part` of the price it costs, the `joy` it brings, its `people` with what they hold, or a `stand`. An act has words to `cheer` with and something that flies, `throws`. What is there the whole night `is_extra` |
| `lands.json` | what the way through a place looks like on the map, by the id of the place: the `ground` (`street`, `sand` or `field`), `water` on one side or not, the sights `beside` the way, and the one `far` away at its end |
| `sights.json` | sights for the map, such as a palm or a lighthouse: how `wide` they are, in metres from the middle, and the simple shapes they are made of |
| `stations.json` | live stations for the radio: a `name` and a `url` that starts with `https://` and sends mp3. Ask the station first |
| `street.json`, `stages.json`, `accounts.json` | the rival himself, the stages of the café, and its books. Only one pack can have each, and the game brings them all |
| `art/upgrades/<id>` | icon of something in the shop |
| `art/places/<id>_day`, `_night` | pictures of the street |
| `art/people/<id>.person` and `.webp` | the 3D body and the portrait of a new person |
| `art/drinks/<id>` | icon of a new drink |
| `sound/lines/` | everything that is said in the stories, on the cards and about the books. A recording is found by its words, see below |
| `sound/parties/` | for a big night `<party>-song`, `-poem`, `-happy` and `-sad`, for an act `<act>-hi`, `-song` and `-bye` |

`accounts.json` has the books of the café. Every one of its `chapters` comes `after` so many won
nights: `wages`, `rent`, `bills` and `stock`, and says `how` it works. The `workers`, the `rent` and the `loan` have a `price`
and what `each_night` adds to it, and a `warning` of what comes of not paying. An unpaid worker or bill
has an effect as long as it is `late`, like one in the shop. A bill costs more for each thing it comes
`from`, or for each drink. The `goods` are what drinks are made of; each stands on the shelves in a
`holder`: a `jar`, a `crate` or a `tray`.

A pack adds things. It cannot change what another pack brought, and it holds no code.

## Recorded lines

Whoever says something is heard if `sound/lines/` has a recording of exactly these words: its name is
who says it and the first 12 letters of the MD5 of the words, such as `boss-0f3a91c27be4.mp3`. The same
words in another night need no second recording in the pack. After a change to any words, take the
recordings again, from the folder of the game:

```bash
python3 tools/sounds/take_lines.py --missing ../Hakawy-me ../hakawy-packs/packs/*
```

`--missing` also lists what nobody recorded. `tools/stages/words/recorded.json` has the lines that the
nights say in the recorded words, not in those of the stories. `words/scenes.json` has what was recorded
about each place. Every line of it is used: in the talk before a night, in the two answers, or as small
talk while the café is open. Do not change a word there, or the recording is not found anymore.

## Old and new games

Every game has an engine level (`EngineInfo.LEVEL`). The builder finds the lowest level a pack
needs from what the pack uses, and writes it into the pack. A player whose game is older keeps the
newest version that still fits, so leave the old versions in `packs.json` and online.

## People

`tools/people` turns the sculpted people of the first game into `.person` files. It reads
their data and runs none of the old code. `person_model.gd` in the game explains the format.

```bash
g++ -O2 -o tools/people/slim tools/people/slim.cpp
```
```bash
python3 tools/people/decode.py <people.js> raw.pkl
```
```bash
python3 tools/people/make_people.py raw.pkl <people.mjs> <output folder> nub,shaby 18000 7000
```
