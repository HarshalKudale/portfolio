#!/usr/bin/env bash
# Draws pictures of the site in Blender and writes them into the site.  ./draw.sh [--draft] hero | phone | lost | <project> ...
# --draft only draws into out/, small and fast, and leaves the site alone.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p out
final=--final; if [ "${1:-}" = --draft ]; then final=; shift; fi
blend() { blender -b --factory-startup --python-exit-code 1 --python "$1" -- "${@:2}" $final; }
files() { if [ -n "$final" ]; then python3 files.py "$@"; fi; }
for what in "$@"; do
  case $what in
    hero) blend wire.py out/wide; files out/wide hero-wide ../static/scenes 1100 2200
          blend wire.py out/tall --tall; files out/tall hero-tall ../static/scenes 700 1400 ;;
    phone) blend loose.py out/phone phone; files out/phone phone ../static/scenes 1100 2200 ;;
    lost) blend loose.py out/lost lost; files out/lost lost ../static/scenes 900 1800 ;;
    *) script=$what.py; [ "$what" = gta6-spoiler-shield ] && script=gta6.py
       blend "$script" "out/$what"; if [ -n "$final" ]; then python3 export.py "$what"; python3 cards.py "$what"; fi ;;
  esac
done
