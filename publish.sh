#!/bin/sh
# Builds the pages and publishes them: commits them to the gh-pages branch, checked out in site/.
set -e
cd "$(dirname "$0")"
[ -e site/.git ] || { git fetch origin gh-pages; git worktree add site gh-pages; }
git -C site pull -q --ff-only origin gh-pages
python3 build_cate.py
git -C site add -A
git -C site diff --cached --quiet && { echo "Nothing changed."; exit 0; }
git -C site commit -q -m "${1:-Update the pages}"
git -C site push -q origin gh-pages
echo "Published. The site updates in a minute or so."
