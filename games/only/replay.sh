#!/bin/sh
set -eu
cd "$(dirname "$0")"
swiftc window.swift -o .work/window
python3 play.py "run-$(date +%Y%m%d-%H%M%S)" 410 1701 2573 2574 2620 3290
