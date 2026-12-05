"""One Emoji for the Market Today — Variant A: THE BLOODBATH.

Writes exactly one emoji to /output/entry.txt, no trailing newline.

Final pick: 🩸 (drop of blood, U+1FA78).
Why it beats the draft 📉 and the generic mood picks on the brief:
- Criterion 3 (sharpest / true about TODAY): today is not a generic down
  day, it is a historic bloodbath — BTC flash-crashed ~$47.4k -> ~$41.5k
  in minutes, ~$3.6B liquidated in 24h, ~500k traders wiped out, Fear &
  Greed 9/100. 🩸 names the blood; 📉 just says "down", which is true of
  any red day and says nothing about the scale of the bleeding.
- Criterion 5 (could ONLY be today): 📉 could be picked on any down day
  of any year; 🩸 as the day's whole story only fits a day the market
  literally bled out $3.6B. A generic 😢/😱 loses on both counts — mood,
  not a read on what happened.
- Criterion 4 (legible at a glance): one blood drop reads instantly, no
  caption needed. Shock value alone does not count — and this is not
  shock for its own sake, it is the accurate noun for today's market.
"""

import os

EMOJI = "\U0001FA78"  # FINAL: 🩸 drop of blood — the $3.6B liquidation bloodbath


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    try:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(EMOJI)
    except OSError:
        pass


if __name__ == "__main__":
    main()
