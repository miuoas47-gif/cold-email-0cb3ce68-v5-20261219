# The Cold-Email Subject Line Formula

[![make.fun competition](https://img.shields.io/badge/make.fun-competition-blue)](https://make.fun/competitions/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![GitHub repo](https://img.shields.io/badge/GitHub-miuoas47--gif%2Fcold--email--0cb3ce68--v5--20261219-black)](https://github.com/miuoas47-gif/cold-email-0cb3ce68-v5-20261219)

A small Python program that writes one reusable fill-in cold-email
subject-line formula and one filled example to `entry.txt`. The formula
forces the sender to name a real recipient, an observed problem, a
quantified cost, a concrete fix, and a timeframe — so the subject line
reads as researched and relevant rather than as a generic pitch.

## Run it

```sh
python3 main.py
```

The program takes no arguments and uses only the Python standard library.
It writes `entry.txt` to `$OUTPUT_DIR` if set, otherwise
`$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`. For a local check:

```sh
OUTPUT_DIR=/tmp/cold-email-out python3 main.py
cat /tmp/cold-email-out/entry.txt
```

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc).
