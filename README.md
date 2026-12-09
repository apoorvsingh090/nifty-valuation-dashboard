<p align="center">
  <a href="https://github.com/apoorvsingh090/nifty-valuation-dashboard/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/apoorvsingh090/nifty-valuation-dashboard/ci.yml?branch=main" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License: MIT"></a>
  <a href="https://nifty-valuation-dashboard-ukginbjcfbe7kh8szddxhi.streamlit.app/"><img src="https://img.shields.io/badge/live-Streamlit-ff4b4b" alt="Live on Streamlit"></a>
</p>

# NSE Index Valuation — can P/E or P/B actually time entries?

> **Most PE-timing charts lie by mixing methodologies. This one starts in April 2021.**
> For 20 NSE indices: is P/E a sizing tool, context-only, or avoid-for-timing —
> graded on era-correct statistics and tested against forward returns.

> **Live demo: https://nifty-valuation-dashboard-ukginbjcfbe7kh8szddxhi.streamlit.app**
> *(Streamlit Community Cloud; sleeps when idle. Educational — not investment advice.)*

| Typical valuation dashboard | This one |
|---|---|
| Percentiles over mixed standalone+consolidated history | **Consolidated era only (Apr-2021 onward)** — NSE's 31-Mar-2021 break (Nifty 50: 40.43 → 33.20 overnight) is marked, not averaged away |
| "PE is cheap!" with no outcome test | Forward-return analysis: corr(PE→fwd 12m/36m), bucket medians, tilt-vs-buy-hold backtest |
| One verdict fits all indices | Per-index grading: **Good sizing tool / Fair / Context only / Avoid for timing** (earnings-distorted ratios get flagged, not traded) |
| Entry/exit signals from valuation alone | Explicitly *sizing-first*: binary entry/exit is almost never recommended on valuation alone |

## What you'll see when you open it

- **Overview table** — every index's current PE/PB vs its own era percentiles, signal bands (Cheap → Extreme), and sizing verdicts; CSV export included
- **Per-index detail** — ratio history with the 2021 break line, forward-return buckets, and the tilt backtest where long price history exists

## Data

- Valuation: NSE Indices monthly PE/PB/dividend-yield via Downstox free CSV (`/api/index-pe/<slug>/download`), cached in `data/pe/`.
  Refresh: `python fetch_history.py`
- Prices: local minutely parquet (`LOCAL_PARQUET_DIR`, default `D:\index_minutely`) → Yahoo chart API
  (`^NSEI`, `^NSEBANK`, `^CNXIT`, `^NSMIDCP`). Other Yahoo sectorals are discontinued → valuation-only mode by design.

**Critical:** like-for-like stats use consolidated-earnings era only (Apr-2021 onward).
NSE switched from standalone on 31 Mar 2021 (Nifty 50 40.43 → 33.20 overnight, no price move).

## Run locally

```bash
pip install -r requirements.txt
python fetch_history.py   # optional refresh
streamlit run app.py
```

## Deploy

Primary: [Streamlit Community Cloud](https://share.streamlit.io/) — import the repo, main file `app.py`
([live demo](https://nifty-valuation-dashboard-ukginbjcfbe7kh8szddxhi.streamlit.app/)).

Alternative (Render): Blueprint via `render.yaml`, or manual Web Service:
- Runtime: Python, Build: `pip install -r requirements.txt`
- Start: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true`
- Python version: `3.11.9` (`runtime.txt`)

No secrets required. Educational tool, not investment advice.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for data rules and the PR process;
[CHANGELOG.md](CHANGELOG.md) tracks changes. By participating you agree to
the [Code of Conduct](CODE_OF_CONDUCT.md). Use the issue templates for bugs
and feature requests.

## Security

Report tooling vulnerabilities privately via
[GitHub Security Advisories](https://github.com/apoorvsingh090/nifty-valuation-dashboard/security/advisories);
see [SECURITY.md](SECURITY.md).

## License

MIT — see [LICENSE](LICENSE).
