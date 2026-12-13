#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason.

Deterministic entry generator for the make.fun bounty
"Bitcoin Next Friday: One Number, One Reason"
(slug: u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

Target: the Bitcoin (BTC) closing price in USD on Friday 18 December 2026.

Market snapshot (researched 13 December 2026, all figures from public
sources cited in README.md):
  * BTC spot price on 13 Dec 2026: about $47,900 (CoinGecko data via
    Bybit, $47,942; other public trackers $47,600-$48,026 the same day).
  * The week of 7-11 Dec 2026: BTC bounced off a $46,693 low (10 Dec)
    and was rejected at $51,000; it closed 12 Dec at $48,167.
  * US spot Bitcoin ETFs took in a net $571 million in the week ended
    11 Dec 2026, snapping a six-week outflow streak (The Block /
    SoSoValue data).
  * Dated catalyst: Friday 18 Dec 2026, 08:00 UTC, about $1.56 billion
    of Deribit Bitcoin options expire (weekly expiry), with max pain at
    $51,000. CME Bitcoin Friday Futures (BFFZ2618) also settle on
    18 Dec 2026, and monthly options on BlackRock's IBIT expire the
    same day.

Reasoning: the Dec 18 expiry concentrates hedging and pinning flows
toward the $51,000 max-pain strike, and ETF buyers have just returned
after six weeks of outflows, so price grinds up from ~$47,900 toward
max pain without clearing the $51,000 rejection level set the prior
week. The forecast is set two-thirds of the way from the 13 Dec
snapshot toward max pain, rounded to the nearest $500.

No network, clock, or randomness is used at runtime: every input is a
constant below, so the output is byte-identical on every run.
"""

import os

# --- Market snapshot constants (13 December 2026) -------------------------
SNAPSHOT_PRICE_USD = 47_900      # BTC spot, ~13 Dec 2026 (CoinGecko)
PRIOR_WEEK_LOW_USD = 46_693       # 10 Dec 2026 intraday low (Finnhub/Binance)
PRIOR_WEEK_REJECTION_USD = 51_000  # BTC rejected at $51,000 in week of 7-11 Dec
EXPIRY_MAX_PAIN_USD = 51_000     # Deribit 18 Dec 2026 weekly expiry max pain
EXPIRY_NOTIONAL_USD = 1_560_000_000  # ~$1.56B Deribit options expiring 18 Dec 2026

# --- Forecast ---------------------------------------------------------------
# Expiry-week pinning pulls price from the snapshot toward max pain.
# We take two-thirds of the gap: the pull is real (ETF inflows returned,
# $571M in the week ended 11 Dec) but the $51,000 level already rejected
# price once, so the close lands below it.
GAP_TO_MAX_PAIN = EXPIRY_MAX_PAIN_USD - SNAPSHOT_PRICE_USD
RAW_FORECAST = SNAPSHOT_PRICE_USD + (2 * GAP_TO_MAX_PAIN) // 3
# Round to the nearest $500 for a clean, exact single number.
FORECAST_PRICE_USD = int(round(RAW_FORECAST / 500.0) * 500)
# Sanity: the forecast must sit between the snapshot and max pain,
# below the level that already rejected price once.
assert SNAPSHOT_PRICE_USD < FORECAST_PRICE_USD < EXPIRY_MAX_PAIN_USD

ENTRY = (
    f"${FORECAST_PRICE_USD:,} — Friday's $1.56B Deribit options expiry "
    "pins price toward $51,000 max pain after spot ETFs took in $571M last week."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
