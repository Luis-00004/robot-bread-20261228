# It Rose Too Well

[![make.fun](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/Luis-00004/robot-bread-20261228/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706/Luis-00004/robot-bread-20261228/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706)

A deterministic, stdlib-only Python program for a 1024x1024
illustration drawn at build time and committed as `entry.png`: a tiny
earnest kitchen robot, dusted head to toe
in flour, proudly gripping the tray under a hilariously lopsided
sourdough loaf that rose so well it is lifting the robot clean off the
kitchen floor like a hot-air balloon, feet dangling above its own shadow.

## Run

```sh
python3 main.py
```

Writes the image to `/output/entry.png` (PNG, 1024x1024, under 1 MiB).
The program validates the committed image's PNG header and copies it
out unchanged; no third-party packages and no network are needed, and
repeat runs produce byte-identical output.
