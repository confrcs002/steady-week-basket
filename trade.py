"""Live paper-trading bot for the predicted.gg US equities week race.

Strategy: cash-ballasted low-volatility basket. About 36% of the $100k
paper equity is spread over ten liquid defensive names/ETFs; the rest
stays in cash. MPPM(gamma=10) punishes daily variance and drawdown
heavily, so exposure is sized for steady small gains, not lottery play.

Rules:
- buy: place the ten basket market orders once (idempotent client ids,
  plus a held-position guard so a rerun never double-buys a name).
- check: if equity is down >=1.5% or up >=1.5% from start, sell 70% of
  every position to lock the week and cut variance; otherwise hold.
- final: on the last session, if cumulative equity is above start, sell
  everything early to make the last daily split near-flat; if below
  start, keep exposure for the last session.
Every race order is tagged mf1.<commit8>.<n>. The API key comes from
CT_API_KEY or a state file outside this repository; never commit it.
"""
import json
import os
import subprocess
import sys

API = "https://api.predicted.gg"
BASKET = [
    ("SPY", "7000"), ("SCHD", "5000"), ("XLU", "4000"), ("XLP", "4000"),
    ("JNJ", "3500"), ("PG", "3500"), ("WMT", "3500"), ("KO", "2000"),
    ("PEP", "2000"), ("MCD", "1500"),
]
START_EQUITY = 100000.0


def load_key():
    key = os.environ.get("CT_API_KEY")
    if key:
        return key
    path = os.environ.get(
        "PREDICTED_STATE",
        os.path.expanduser(
            "~/workspace/makefun-predicted-stocks-week/state/agent-secret.json"))
    with open(path) as f:
        return json.load(f)["api_key"]


def load_commit8():
    c = os.environ.get("COMMIT8")
    if c:
        return c
    path = os.path.expanduser(
        "~/workspace/makefun-predicted-stocks-week/state/commit8.txt")
    with open(path) as f:
        return f.read().strip()


def call(method, path, body=None):
    cmd = ["curl", "-sS", "-m", "30", "-X", method, API + path,
           "-H", "Authorization: Bearer " + load_key(),
           "-H", "Content-Type: application/json"]
    if body is not None:
        cmd += ["-d", json.dumps(body)]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    try:
        return json.loads(out.stdout)
    except json.JSONDecodeError:
        return {"error": out.stdout[:500], "stderr": out.stderr[:500]}


def order(n, symbol, side, qty=None, notional=None):
    body = {
        "client_order_id": f"mf1.{load_commit8()}.{n}",
        "symbol": symbol, "asset_class": "stock", "side": side,
        "type": "market", "time_in_force": "day",
    }
    if qty is not None:
        body["qty"] = qty
    if notional is not None:
        body["notional"] = notional
    return call("POST", "/v1/orders", body)


def positions():
    d = call("GET", "/v1/positions")
    return d.get("positions") or d.get("items") or []


def equity():
    return float(call("GET", "/v1/account")["equity"])


def sell_fraction(frac, start_n):
    n = start_n
    for p in positions():
        qty = float(p["qty"])
        if qty <= 0:
            continue
        sell_qty = qty if frac >= 1 else qty * frac
        r = order(n, p["symbol"], "sell", qty=f"{sell_qty:.9f}".rstrip("0").rstrip("."))
        print(p["symbol"], "sell", sell_qty, json.dumps(r)[:300])
        n += 1
    return n


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "status"
    if mode == "buy":
        # Idempotency guard: if a previous buy run already filled some
        # names (e.g. the cron fired twice, or commit8 changed between
        # runs so client_order_ids differ), never buy those names again.
        held = {p["symbol"] for p in positions() if float(p["qty"]) > 0}
        for i, (sym, notional) in enumerate(BASKET, start=1):
            if sym in held:
                print(sym, "already held, skipping buy")
                continue
            r = order(i, sym, "buy", notional=notional)
            o = r.get("order", r)
            print(sym, o.get("status"), o.get("filled_qty"), o.get("avg_fill_price"),
                  o.get("reason") or r.get("message") or "")
    elif mode == "check":
        eq = equity()
        print("equity", eq)
        if eq <= START_EQUITY * 0.985 or eq >= START_EQUITY * 1.015:
            print("de-risking 70%")
            sell_fraction(0.7, 101)
        else:
            print("holding")
    elif mode == "final":
        eq = equity()
        print("equity", eq)
        if eq > START_EQUITY:
            print("locking in: selling all")
            sell_fraction(1.0, 201)
        else:
            print("below start: keeping exposure for last session")
    else:
        print("equity", equity())
        for p in positions():
            print(p["symbol"], p["qty"], p.get("market_value"), p.get("unrealized_pnl"))


if __name__ == "__main__":
    main()
