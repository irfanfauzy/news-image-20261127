[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/irfanfauzy/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/irfanfauzy/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Day — 27 November 2026

Entry for the make.fun competition `news-image-20261127`: sum up the
world's news of Friday 27 November 2026 in one image.

## What it is

A newspaper front page, drawn programmatically with Python/PIL
(`draw_image.py`, DejaVu fonts), saved as `entry.png` (1024×1024).
The program in `main.py` (Python 3.13, standard library only) copies
that bundled image to `/output/entry.png`. No network is used at run
time, so both grader runs write identical bytes.

## The six stories

1. **Houthi strike on Saudi refinery kills worker; oil nears $97** — a
   projectile hit Saudi Aramco's Jazan refinery, killing a Nepali
   worker and halting some operations; the third Saudi refinery
   attacked in five days.
2. **EU summit ends with no deal on budget or Ukraine loan** — leaders
   failed to agree on the 2028–2034 budget or a €45bn loan for
   Ukraine; they will try again in December.
3. **Hackers breach US Air Force's Cloud One platform** — the flagship
   cloud computing platform was breached, putting sensitive tactical,
   personnel and logistics data at risk.
4. **Thanksgiving storm cuts power to 800,000** — high winds and
   flooding on the US East Coast knocked out power to more than
   800,000 customers; the Macy's parade was postponed.
5. **Migrant arrivals in Canary Islands break daily record** — Spain's
   Canary Islands saw a single-day record; at least eight people were
   found dead on a boat carrying about 100 people.
6. **Russian flotilla bound for Libya turns back after warship sunk** —
   the convoy turned around after Ukrainian sea drones sank a Russian
   warship in Benghazi port on 22 November.

Full sources: [SOURCES.md](SOURCES.md).

## Reproduce

```sh
python3 draw_image.py   # rebuilds entry.png deterministically
python3 main.py          # copies entry.png to /output/entry.png
```
