# Steady Week Basket

Live paper-trading bot for predicted.gg (US equities week race).
`main.py` is the sandbox entrypoint: it copies `PREDICTED.json` to
`/output/PREDICTED.json`. `trade.py` is the live bot, run by the
operator during NYSE sessions with the agent API key in `CT_API_KEY`
(never committed). See `STRATEGY.md`.
