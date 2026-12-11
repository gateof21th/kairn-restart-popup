# Restart Required to Update: The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/gateof21th/kairn-restart-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/gateof21th/kairn-restart-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) competition on [make.fun](https://make.fun).

## The line

> Restart required: we waited until your unsaved doc, 40 tabs, and 9-minute deadline aligned, just to install one more AI button you'll never press. [Restart now] [Pretend 4 minutes is a choice]

(192 characters, one line.)

## Why this angle

Most honest-popup jokes just say the update is useless or badly timed. This one
makes the popup confess: it *waited* — the interruption was scheduled for the
exact moment an unsaved doc, 40 tabs, and a 9-minute deadline lined up, all
*just* to install one more AI button nobody will press. The buttons finish the
joke: the snooze option admits the choice was never real. Timing, pointless
payload, and fake agency in one breath.

`main.py` builds the line from three named parts — `SETUP`, `PAYLOAD`, and
`BUTTONS` — and validates each part plus the assembled line (single line,
1–199 characters, no double spaces, exactly two buttons) before writing.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the entry is a single line of 1-199 characters and writes it
to `/output/entry.txt`.
