# Steady Week Basket

Cash-ballasted low-volatility US equities basket for the predicted.gg
week race, scored by annualized MPPM (gamma = 10) over five NYSE
sessions. That score punishes daily variance and drawdown heavily, so
the bot invests about 36% of the $100,000 paper equity across ten
liquid defensive names (SPY, SCHD, XLU, XLP, JNJ, PG, WMT, KO, PEP,
MCD) and keeps the rest in cash.

- Entry: ten tagged market buys in the first session (also clears the
  minimum-fill and order-tagging gates).
- Risk brake: if equity moves 1.5% either way from start, sell 70% of
  every position to lock the week and cut variance.
- Last session: if cumulative equity is above start, sell everything
  early so the final daily split is near-flat; if below start, keep
  exposure for the last session.
- No leverage, no shorts, no options, stocks only.
