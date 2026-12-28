#!/usr/bin/env python3
"""Build live/index.html (the /live/ code-entry page) from live/fallback.html.

GitHub Pages serves /live/<code> through 404.html -> live/fallback.html, which
returns HTTP 404. live/index.html gives /live/ itself a real 200 page with the
same viewer (with no code it shows the code-entry form). Only head meta differ:
indexable, canonical /live/, og:image. Rerun after every fallback.html edit.
"""
import pathlib, sys

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / "live" / "fallback.html").read_text()
OG = """  <meta property="og:site_name" content="Scoreboard With Timer" />
  <meta property="og:url" content="https://scoreboardwithtimer.com/live/" />
  <meta property="og:image" content="https://scoreboardwithtimer.com/assets/og-image.jpg" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt" content="Live score link: Eagles 52, Tigers 49, clock 01:31, quarter 4" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="Watch a Live Game – Scoreboard With Timer" />
  <meta name="twitter:description" content="Enter a game code to follow the score, period and game clock live in your browser." />
  <meta name="twitter:image" content="https://scoreboardwithtimer.com/assets/og-image.jpg" />
"""
reps = [
    ("<!DOCTYPE html>\n", "<!DOCTYPE html>\n<!-- GENERATED from live/fallback.html by scripts/build-live-index.py. Do not edit; edit fallback.html and rerun. -->\n"),
    ("<title>Live Score – Scoreboard With Timer</title>", "<title>Watch a Live Game – Scoreboard With Timer</title>"),
    ('  <meta name="robots" content="noindex" />\n', '  <link rel="canonical" href="https://scoreboardwithtimer.com/live/" />\n'),
    ('<meta property="og:title" content="Live Score – Scoreboard With Timer" />', '<meta property="og:title" content="Watch a Live Game – Scoreboard With Timer" />'),
    ('  <meta property="og:site_name" content="Scoreboard With Timer" />\n', OG),
]
out = src
for old, new in reps:
    if old not in out:
        sys.exit(f"build-live-index: expected text not found in fallback.html: {old.strip()[:60]}")
    out = out.replace(old, new, 1)
(root / "live" / "index.html").write_text(out)
print("wrote live/index.html")
