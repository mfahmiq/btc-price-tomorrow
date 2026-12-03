# ENTRY-STATUS.md — btc-price-tomorrow

Bounty: `u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe`
Predicted close: **2026-12-06** (entries close 2026-12-05T14:20Z).
Status: built, verified locally. NOT pushed, NOT submitted — parent handles
push + local check on handoff. Submit HELD until Fahmi says "lanjut".

## Anchor (December 3, 2026, ~16:07 UTC)

- BTC ~$54,721 on Binance; day range $50,923–$60,003; down ~11% on the day.
- Dec 2 close $58,935; Dec 1 close $59,696; prior week chop $59,000–$61,000.
- Trigger: NSA/Cloudflare post-quantum cryptography warning; $2.27B in
  crypto liquidations; 4-hour RSI at 19; market in "extreme fear".
- Nothing about the protocol changed — the fear is about cryptography years
  from now, not about today's chain.

## Candidates (12)

| # | Price | Reasoning angle |
|---|-------|-----------------|
| C1 | $48,000 | Panic continuation: quantum fear unresolved, ETF outflows persist, slide continues |
| C2 | $50,500 | $50,000 defended but barely; dead-cat, no real bounce |
| C3 | $52,000 | Flat retest of the Dec 3 low; fear persists, no direction |
| C4 | $54,000 | Modest bounce; partial retracement of the crash day |
| C5 | $55,500 | Oversold bounce to the crash-day range midpoint ($52,000–$58,900); RSI 19 + $2.27B flush + $50,000 defended |
| C6 | $56,800 | Bounce to pre-crash support turned resistance near $57,000 |
| C7 | $58,900 | Full recovery to the Dec 3 open; quantum fear dismissed as noise |
| C8 | $60,200 | Reclaim $60,000 psychological level; short squeeze |
| C9 | $47,250 | Breakdown below $50,000; liquidation cascade to Aug 2024 lows |
| C10 | $53,300 | Chop around the Dec 3 close; indecision, no conviction |
| C11 | $51,000 | New low on thin weekend liquidity; sellers keep pressing |
| C12 | $57,400 | Bounce plus ETF dip-buying flows returning |

## Tournament bracket

Judged pairwise against the published judge brief, criteria in weight
order: (1) definite call + reason, (2) concrete market reasoning,
(3) cause-to-price chain, (4) falsifier named without hedging,
(5) tight writing. First criterion where they differ decides, unless a
later one differs by much more.

### Round 1

- **C1 vs C2 → C2.** Both definite; C2 names the defended round number
  $50,000 and a falsifier (a break of it), a tighter chain than C1's vague
  "fear persists" slide.
- **C3 vs C4 → C4.** A flat retest (C3) is barely a call with barely a
  reason; C4's bounce has a cause (oversold + flush) leading to a number.
- **C5 vs C6 → C5.** C5's midpoint is arithmetic from the crash day's own
  range; C6's "$57,000 resistance" is a rounder, less-derived level.
- **C7 vs C8 → C7.** Full recovery to the actual Dec 3 open is anchored to
  a real printed level; C8's squeeze above $60,000 is more speculative.
- **C9 vs C10 → C9.** A breakdown call has a concrete trigger ($50,000
  breaks → cascade); C10's chop is a hedge dressed as a forecast.
- **C11 vs C12 → C12.** Weekend thin-liquidity selling (C11) is a guess
  about who shows up; C12's flush-then-dip-buying chain uses observed facts.

### Round 2

- **C2 vs C4 → C4.** "Defended but barely" (C2) concedes the bounce
  without explaining it; C4 explains the bounce that C2 leaves unexplained.
- **C5 vs C7 → C5.** Full recovery in three days (C7) requires the fear to
  be fully dismissed; C5's partial retracement only requires forced sellers
  to be done — a stronger, more credible chain.
- **C9 vs C12 → C12.** C9 needs $50,000 to break, which has not happened
  yet (intraday low held near $50,923); C12 builds on the flush that
  already happened.

### Round 3

- **C4 vs C5 → C5.** Both bounce calls; C5's midpoint arithmetic
  ($52,000 + $58,900) / 2 ≈ $55,450 → $55,500 is the tightest
  cause-to-price chain in the field, while C4's "half retracement" is
  looser and less exact.
- **C5 vs C12 → C5.** C12's ETF dip-buying claim cites no flow numbers;
  C5's chain uses only observed prints (low, open, RSI, liquidation total).
  C5 wins on criterion 2 and 3.

## Champion

**C5 — $55,500.**

> Bitcoin closes December 6 at $55,500. Thursday's 11% crash to $52,000 on the quantum warning flushed $2.27B of longs, RSI at 19 — a flush, not a break — so buyers defending $50,000 lift it to the $52,000–$58,900 midpoint. Wrong if $50,000 breaks; then $47,000.

260 characters. One specific price, two sentences of reasoning, falsifier
named ($50,000 breaks → $47,000), no hedge.

## Verification (run 2026-12-03 ~23:12 WIB)

- `python3 main.py` run twice with `MAKEFUN_OUTPUT_DIR` set to temp dirs
  (`/tmp/btcv1`, `/tmp/btcv2`): `cmp` confirms both `entry.txt` outputs
  byte-identical. Exit code 0 both runs.
- Char count: **260**, within 1–280. Valid UTF-8 (em dashes U+2014, en dash
  U+2013 in the range).
- Exactly one price stated as the predicted close: **$55,500**. The other
  dollar figures ($52,000, $58,900, $50,000, $47,000) appear only as
  reasoning levels and the falsifier, not as the predicted close.
