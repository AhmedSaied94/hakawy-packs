#!/usr/bin/env bash
# Fails if a zip that was ever published is gone, was changed, or is not in packs.json as it is:
#   tools/check_published.sh
# Players who have a version would not get the change, and older games still need older versions.
set -euo pipefail
cd "$(dirname "$0")/.."

# What is on main is published. A file that is only on another branch may still change.
changed="$(
	git log origin/main --first-parent --diff-merges=first-parent --diff-filter=MDT --no-renames --format= --name-only -- 'dist/*.zip'
	git diff origin/main...HEAD --diff-filter=MDT --no-renames --name-only -- 'dist/*.zip'
)"
if [[ -n "$changed" ]]; then
	echo "Published files were changed or removed:"
	echo "$changed"
	exit 1
fi
listed="$(jq --raw-output '.packs[] | "dist/\(.id)-\(.version).zip"' dist/packs.json | sort)"
if [[ "$listed" != "$(find dist -name '*.zip' | sort)" ]]; then
	echo "packs.json and the files in dist/ are not the same packs:"
	diff <(echo "$listed") <(find dist -name '*.zip' | sort)
	exit 1
fi
jq --raw-output '.packs[] | "\(.sha256)  dist/\(.id)-\(.version).zip"' dist/packs.json | sha256sum --check --quiet
echo "All $(jq '.packs | length' dist/packs.json) published packs are as they were."
