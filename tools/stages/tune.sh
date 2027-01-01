#!/bin/sh
# Tunes the places, ten at a time:  ./tune.sh <folder of the game> [place ...]
here=$(cd "$(dirname "$0")" && pwd)
game=$1
shift
[ $# -gt 0 ] || set -- cairo alex giza qalyubia monufia gharbia kafr_elsheikh dakahlia sharqia beheira damietta port_said ismailia suez \
	north_sinai south_sinai fayoum beni_suef minya assiut sohag qena luxor aswan red_sea new_valley matrouh
mkdir -p "$here/numbers"
# Old numbers must not pass for new ones if something goes wrong.
for place in "$@"; do rm -f "$here/numbers/$place.json"; done
# shellcheck disable=SC2016 # the inner shell fills these in
printf '%s\n' "$@" | xargs -P 10 -I PLACE nice sh -c \
	'godot --headless --path "$1" --script tools/tune.gd -- "$2/../../packs" "$2/numbers" PLACE 2>/dev/null | grep "^PLACE-"' tune "$game" "$here"
for place in "$@"; do [ -f "$here/numbers/$place.json" ] || echo "FAILED: $place"; done
