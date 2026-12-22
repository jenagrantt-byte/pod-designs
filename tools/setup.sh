#!/bin/sh
# run inside an empty work folder; then copy tools/lib.py next to your design scripts
set -e
npm init -y >/dev/null
npm i @resvg/resvg-js @fontsource/chango @fontsource/bowlby-one
pip install --break-system-packages -q fonttools brotli pillow numpy
