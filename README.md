[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Fawulana/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28-entry/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Fawulana/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28-entry/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

# The Cat's One-Line Resignation Letter

A tiny deterministic Python program that writes one line — at most 25 words — in which a house cat formally resigns its job of living with its human. The chosen line plays the corporate resignation register completely straight ("hostile restructuring", "exit interview") while every concrete grievance is unmistakably a cat's: a litter box moved six inches, and a hairball left on the pillow as the final word.

## Run

```sh
python3 main.py
```

This writes `entry.txt` (the one-line resignation, 25 words, 161 characters plus a trailing newline) into the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, or `/output` when that variable is not set. The output directory is created if needed. The program uses only the Python standard library, takes no input, and needs no network, so every run produces byte-identical output.
