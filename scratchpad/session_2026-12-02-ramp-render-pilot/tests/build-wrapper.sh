#!/usr/bin/env bash
# Builds index-t.html from index.html at run time (a hand-made wrapper once served stale code). Usage: SC=<scratchpad> bash build-wrapper.sh
{ printf '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>'; cat "$SC/ramp3/index.html"; printf '</body></html>'; } > "$SC/ramp3/index-t.html"
