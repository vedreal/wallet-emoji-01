# Candidate emojis — scored against the judge rubric

Competition: One Emoji for Your Wallet Today (u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9).
The line is everything: the judge compares two emojis at a time, weighing in order:
1. shows what a wallet looks like today;
2. funniest, sharpest comic hit on a wallet's mood;
3. most painfully accurate for what a wallet looks like today;
4. instantly understood by every trader, no explanation;
5. exactly one single emoji and nothing else.
Obscurity for its own sake does not count. Each criterion scored 1–5.

Context for "today" (4 Dec 2026): Bitcoin crashed 11% in a day on 3 Dec to about
$53,000, its lowest in about two years; Fear & Greed at 13/100 (extreme fear);
about $810M in leveraged bets wiped out in 24 hours. The dominant wallet mood
is bleeding, rekt, dead. Traders' own word for a red day is "bleeding".

| # | Emoji | Meaning | C1 wallet today | C2 funniest | C3 painfully accurate | C4 instantly understood | C5 one emoji | Total /25 |
|---|-------|---------|-----------------|-------------|-----------------------|-------------------------|--------------|-----------|
| 1 | 🩸 | wallet is bleeding | 5 | 4 | 5 | 5 | 5 | **24** |
| 2 | 💀 | wallet is dead / rekt | 5 | 4 | 4 | 5 | 5 | 23 |
| 3 | 🫠 | wallet is melting away | 4 | 5 | 4 | 4 | 5 | 22 |
| 4 | 💸 | money flew away | 5 | 3 | 4 | 5 | 5 | 22 |
| 5 | 📉 | chart going down | 4 | 2 | 5 | 5 | 5 | 21 |
| 6 | 🪦 | RIP wallet | 4 | 4 | 3 | 4 | 5 | 20 |
| 7 | 🐻 | bear market ate it | 4 | 2 | 4 | 4 | 5 | 19 |
| 8 | 🕳️ | empty hole where money was | 4 | 3 | 4 | 3 | 4 | 18 |
| 9 | 🔥 | wallet on fire | 3 | 3 | 3 | 3 | 5 | 17 |
| 10 | 🥀 | wilted, dying | 3 | 2 | 3 | 2 | 5 | 15 |

## Notes per candidate

- **🩸 (WINNER, 24/25).** "Bleeding" is the exact word traders use for a red day,
  and today the whole market is bleeding. It is darkly funny (criterion 2), the
  most painfully accurate single glyph for a portfolio down double digits
  (criterion 3), and every trader reads it in a glance with no explanation
  (criterion 4). One code point (U+1FA78), 4 bytes UTF-8, nothing else.
  Tie-break edge: smallest possible size (4 bytes); earlier receipt wins any
  remaining tie. Also less likely than 💸/📉/😭 to be one of the 3 fixed house
  anchor texts — a byte-identical match to a house text shares its rate and
  never enters the playoff, so the most cliché money emojis carry extra risk.
- 💀 (23/25). The classic "rekt" glyph, instantly understood. Loses a point on
  accuracy: the wallet is down hard today, not literally zero/dead, and the
  skull is the single most overused rekt symbol, so it is also the most likely
  house-anchor collision after 💸.
- 🫠 (22/25). The funniest glyph here (melting face, very current slang for
  value evaporating) and accurate. Loses on instant understanding: it is newer
  slang, and some judges read it as embarrassment rather than a wallet.
- 💸 (22/25). Perfectly clear, but tired: the joke is a decade old, so its comic
  hit is the weakest of the top four, and it is the single most likely house
  anchor text — submitting it risks sharing an anchor's rate and never entering
  the playoff.
- 📉 (21/25). Painfully accurate and instantly understood, but it is a chart,
  not a wallet, and it is not funny at all — criterion 2 is second in the
  rubric order, so a humourless entry loses most head-to-heads.
- 🪦 (20/25). Dark and funny, but "dead" overstates today: down 11% in a day is
  a bleed, not a funeral.
- 🐻 (19/25). Every trader knows the bear, but it names the market, not the
  wallet, and it carries no joke.
- 🕳️ (18/25). "Empty hole" is evocative, but it is two code points (hole +
  variation selector, 7 bytes) and reads as "empty" rather than "bleeding";
  weaker on instant understanding.
- 🔥 (17/25). Ambiguous: fire can mean "hot/lucky" as easily as "burning
  money", so it fails criterion 4 for many readers.
- 🥀 (15/25). Poetic, but obscure for a trader: a wilted rose is not a wallet
  mood anyone reads at a glance.

## Winner

**🩸 — U+1FA78 BLOOD DROP, 4 bytes UTF-8, written alone to /output/entry.txt
with no trailing newline, so the file is exactly one emoji and nothing else.**
