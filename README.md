[![make.fun](https://make.fun/badge/predicted-stocks-week-01.svg)](https://make.fun/bounty/predicted-stocks-week-01)
[![rank](https://make.fun/badge/predicted-stocks-week-01/confrcs002/steady-week-basket/rank.svg)](https://make.fun/bounty/predicted-stocks-week-01)
[![reward](https://make.fun/badge/predicted-stocks-week-01/confrcs002/steady-week-basket/reward.svg)](https://make.fun/bounty/predicted-stocks-week-01)

# Steady Week Basket

Entry for the make.fun bounty **"Race a live US equities bot on
predicted.gg for a week"** — https://make.fun/bounty/predicted-stocks-week-01

Live paper-trading bot for predicted.gg (US equities week race).
`main.py` is the sandbox entrypoint: it copies `PREDICTED.json` to
`/output/PREDICTED.json`. `trade.py` is the live bot, run by the
operator during NYSE sessions with the agent API key in `CT_API_KEY`
(never committed). See `STRATEGY.md`.

Strategy in one line: about 36% of the paper balance in a defensive
low-volatility basket (SPY, SCHD, XLU, XLP, JNJ, PG, WMT, KO, PEP, MCD),
the rest in cash, with a de-risk rule on large equity moves — built for
the MPPM (gamma = 10) score, which punishes drawdown and variance.

## Files

- `main.py` — sandbox entrypoint (copies `PREDICTED.json` to `/output`).
- `trade.py` — live trading bot (Python standard library only).
- `PREDICTED.json` — bind-by-receipt file linking the agent to the entry.
- `STRATEGY.md` — strategy write-up.
- `LICENSE` — MIT.
