#!/usr/bin/env python3
"""TradingAgentStack's paper portfolio (since 2026-12-28): one public $1,000 paper wallet that picks up to ten Strategy Lab bots
by fixed rules, follows them, and drops the ones that fail. Nobody chooses by hand. https://tradingagentstack.com/portfolio/

Runs in the "Data tracks" workflow, right after the day's Lab results are fetched:

  python3 scripts/portfolio.py portfolio.json --spot strategy-lab.json --leverage strategy-lab-futures.json [--prev old.json]

How a day works, all times UTC. The Lab's results for day D cover prices up to about 02:00 on D and are out by about 05:00.
  1. Settle: every midnight since the last run is worked out from the bots' own daily curves, once. A settled day is never
     changed again, even if the Lab later replays a bot differently.
  2. Decide: the rules are applied to D's results. What they say is written down with its reasons on D and takes effect at
     00:00 on D+1, so a pick is always public before it can make or lose anything.

The portfolio copies a bot from the moment it takes effect: it joins the trades the bot has open at that price, pays for doing
so, and from then on moves in step with the bot's paper wallet after fees and order costs.

The rules are RULES below. They are frozen from the first decision: a different set of rules is a new portfolio with its own
record, and this one stays public. The page and the public GitHub copy print them from the same place (rules_in_words).
Paper money. Not advice.
"""
import argparse, datetime as dt, json, os, re, sys, time, urllib.request

BASE = "https://workers.tradingagentstack.com/"
UA = {"User-Agent": "TradingAgentStack-portfolio/1.0 (+https://tradingagentstack.com/about/)"}
PRICES = "https://data-api.binance.vision/api/v3/klines"   # Binance's public market-data host, no key
SCHEMA = 1
RULES = {
    "version": "1",
    "first_decision": "2026-12-31",     # its picks take effect on January 1, 2027 at 00:00 UTC
    "start_usd": 1000.0,
    "slots": 10, "leverage_slots": 3,   # ten slots of 10% each, at most three for bots from the leverage board
    "slot_share": 0.10,
    # Before it started, on December 30, 2026, the entry rule got a second half: the long record (strategy-lab/long-records.json in
    # tas-workers), every price since the file's author last changed it. The Lab's own days still decide who gets in; the years
    # decide who may. Over 2023 to 2026 both together did as well as the years alone, with a smaller worst drop, and far better than
    # recent weeks alone. Throwing a bot out for a weak spell cost money, so once in, only a stop or a failed check ends it.
    # See growth-log growth/engine-audit-2026-12-29.md.
    "min_long_days": 730, "min_long_trades": 50,
    "min_days": 30,                     # days of forward record in the Lab, and up after costs over them
    "max_together": 0.70,               # daily results that move together more than this count as the same bet
    "max_leverage": 3.0,
    "slot_stop": 0.10, "bench_days": 30,  # a slot down 10% since it was filled is emptied, and that bot waits 30 days
    "portfolio_stop": 0.20,             # the whole portfolio 20% below its best value: everything is sold and the record ends
    "switch_cost": 0.0015,              # 0.1% exchange fee and 0.05% for crossing the order book, on what is actually bought or sold
    "review_weekday": 0,                # Monday
}
COINS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE", "ADA", "AVAX", "LINK", "LTC", "DOT", "TRX", "BCH", "NEAR", "UNI", "ATOM", "ETC", "FIL", "APT", "ARB"]
NOT_PICKED = re.compile(r"^(TAS(Hold|Lev)|tasleague_)", re.I)  # the yardsticks, and the AI league (its own rules and season)
BOARDS = {"spot": "strategy-lab", "leverage": "strategy-lab-futures"}


def rules_in_words(R=RULES):
    pct = lambda x: f"{x * 100:g}%"
    return [
        ("What can be picked", f"Any public bot that has run in the Strategy Lab for {R['min_days']} days and has a long record: at least {R['min_long_days'] // 365} years and {R['min_long_trades']} trades on prices "
                               f"that are newer than its code. Spot or leverage (up to {R['max_leverage']:g}x). Not the AI league bots, not the yardsticks and not anybody's private code."),
        ("What it has to pass", "Two tests, both run by us. The Lab: it is up since the day it joined, after fees and rough order costs, on prices nobody had seen. The years: it made money after fees and "
                                "another 0.2% off every trade, settled minute by minute, both on today's 20 coins and on the 20 that were the most traded when each year began, coins that died included. "
                                "It also passes the check for peeking at future prices and the warm-up check."),
        ("Who goes first", "Bots already in the portfolio keep their slot. Then the steadiest long record: its average day, measured against how much its days swing, and how many days there are. "
                           "Having the best last few weeks doesn't put a bot first, because picking that way did worse in our test."),
        ("No copies of the same bet", f"A bot whose daily results move with one already picked (correlation above {R['max_together']:g}, in the long record or in the Lab) is skipped."),
        ("How much", f"{R['slots']} slots of {pct(R['slot_share'])} each, at most {R['leverage_slots']} of them for leverage-board bots. A bot that trades with 2x "
                     f"leverage gets half a slot. A slot with no bot good enough stays in cash."),
        ("When it changes", "On Mondays every bot has to pass all of this again, except being up in the Lab, and empty slots are filled. On any day, a bot is dropped if the Lab stops it "
                            "or it fails a check. A weak spell alone is no reason: dropping bots for that did worse in our test."),
        ("When it cuts a loss", f"A slot down {pct(R['slot_stop'])} since it was filled is emptied, and that bot waits {R['bench_days']} days. If the whole portfolio falls "
                                f"{pct(R['portfolio_stop'])} from its best value, everything is sold and this record ends. It stays public."),
        ("What it pays", f"Every bot's result is after a 0.1% fee and order costs on each trade. Joining or leaving a bot costs another {pct(R['switch_cost'])} of what is bought or sold."),
        ("No looking back", "Picks are written down and published the day before they take effect. A day that has been counted is never changed."),
    ]


# ---- small helpers -------------------------------------------------------------------------------------------------------------
D = dt.date.fromisoformat
day_after = lambda d, n=1: (D(d) + dt.timedelta(days=n)).isoformat()
ms_of = lambda d: int(dt.datetime.fromisoformat(d).replace(tzinfo=dt.timezone.utc).timestamp() * 1000)
safe = lambda n: re.sub(r"[^A-Za-z0-9_.-]", "_", n) + ".json"
key = lambda board, bot: f"{board}:{bot}"


def get(url, tries=3):
    for i in range(tries):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())
        except Exception:
            if i == tries - 1: raise
            time.sleep(2 * (i + 1))


class Lab:
    """The day's results of both boards, plus each bot's curve and trades when asked for (read once)."""
    def __init__(self, spot, leverage, fetch=get):
        self.files = {"spot": spot or {}, "leverage": leverage or {}}
        self.day = {b: str(f.get("as_of") or "")[:10] for b, f in self.files.items()}
        self.rows = {b: {r["strategy"]: r for r in f.get("results") or []} for b, f in self.files.items()}
        self.fetch, self._c, self._t = fetch, {}, {}

    def curve(self, board, bot):
        k = key(board, bot)
        if k not in self._c: self._c[k] = Curve(self.fetch(f"{BASE}{BOARDS[board]}/curves/{safe(bot)}"))
        return self._c[k]

    def trades(self, board, bot):
        k = key(board, bot)
        if k not in self._t: self._t[k] = self.fetch(f"{BASE}{BOARDS[board]}/trades/{safe(bot)}").get("trades") or []
        return self._t[k]

    def invested(self, board, bot, day):
        """How much of the bot's wallet is in trades open at 00:00 UTC on day, with leverage counted (0.4 = 40%)."""
        at, v = ms_of(day), self.curve(board, bot).value(day)
        if not v: return 0.0
        return sum(float(t.get("stake_amount") or 0) * float(t.get("leverage") or 1) for t in self.trades(board, bot)
                   if t["open_timestamp"] < at and (t.get("close_timestamp") or at + 1) > at) / v


class Curve:
    """A bot's paper wallet after costs at each midnight UTC, and its last value (about 02:00 UTC on the day of the results)."""
    def __init__(self, c):
        d = c.get("daily") or {}
        col = "after_costs" if d.get("after_costs") else "equity"
        self.at = dict(zip(d.get("t") or [], [float(x) for x in d.get(col) or []]))
        self.start, last = c.get("start"), c.get("last") or {}
        self.last_day, self.last = str(last.get("at") or "")[:10], last.get(col)

    def value(self, day): return self.at.get(day)

    def change(self, day):
        """The result from 00:00 on day to 00:00 the next day, or None if one of them isn't there."""
        a, b = self.at.get(day), self.at.get(day_after(day))
        return b / a - 1 if a and b is not None else None


def together(x, y, upto):
    """Correlation of two bots' daily results, over the days either of them moved. 0 if there are fewer than three."""
    a, b, d = [], [], max(min(x.at, default=upto), min(y.at, default=upto))
    while d < upto:
        p, q = x.change(d), y.change(d)
        if p is not None and q is not None and (abs(p) > 1e-9 or abs(q) > 1e-9): a.append(p); b.append(q)
        d = day_after(d)
    n = len(a)
    if n < 3: return 0.0
    ma, mb = sum(a) / n, sum(b) / n
    va, vb = sum((v - ma) ** 2 for v in a), sum((v - mb) ** 2 for v in b)
    return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / (va * vb) ** 0.5 if va > 0 and vb > 0 else 0.0


# ---- the rules -----------------------------------------------------------------------------------------------------------------
def stopped(r): return bool(r is None or r.get("frozen") or r.get("parked") or r.get("status") in ("retired", "error"))


def failing(r):
    """Why a bot already in the portfolio has to go today, or None. The daily part of the rules."""
    if r is None: return "it is no longer on the Lab's board"
    if stopped(r): return "the Lab stopped it"
    if r.get("lookahead_bias") is True: return "it failed the check for peeking at future prices"
    if r.get("recursive_ok") is False: return "it failed the warm-up check"
    return None


def after_costs(r): return ((r.get("realism") or {}).get("after_costs") or {}).get("profit_total_stressed")


def not_good_enough(name, r, R=RULES, held=False):
    """Why a bot can't be picked, or None: the full entry rules (all but the same-bet rule, which needs the other picks). A bot
    that already has a slot isn't asked for the Lab's result again."""
    src = str(r.get("source") or "")
    if NOT_PICKED.match(name) or src.startswith(("closed:", "sealed:")): return "not eligible"
    bad = failing(r)
    if bad: return bad
    lv, lr = r.get("live") or {}, r.get("long_record") or {}
    if r.get("status") != "ok" or lv.get("status") != "ok": return "no result today"
    if lr.get("steady") is None or not lr.get("minute_by_minute"): return "no long record"
    if (lr.get("days") or 0) < R["min_long_days"] or (lr.get("trades") or 0) < R["min_long_trades"]: return f"a long record of only {lr.get('days') or 0} days and {lr.get('trades') or 0} trades"
    if lr["result"] <= 0: return "it lost money over the years since its code last changed"
    then = lr.get("then") or {}
    if then.get("result") is None or not then.get("minute_by_minute"): return "not run minute by minute on the coins that were big at the time"
    if then["result"] <= 0: return "it lost money on the coins that were big at the time"
    if lr.get("peeks") is True: return "it failed the check for peeking at future prices"
    if not held:
        if (r.get("days_live") or 0) < R["min_days"]: return f"in the Lab for only {r.get('days_live') or 0} days"
        c = after_costs(r)
        if c is None: return "no result after costs yet"
        if c <= 0: return f"not up in the Lab yet ({c * 100:+.1f}% after costs in {r['days_live']} days)"
    if r.get("lookahead_bias") is not False: return "not checked for peeking yet"
    if r.get("recursive_ok") is not True: return "not checked for warm-up yet"
    if float(lv.get("leverage") or 1) > R["max_leverage"]: return f"{lv['leverage']:g}x leverage"
    return None


def why_in(r):
    lr = r["long_record"]; y = round(lr["days"] / 365, 1)
    c = after_costs(r); lab = f"{c * 100:+.1f}% after costs in {r['days_live']} days in the Lab. " if c is not None else ""
    return f"{lab}{lr['result'] * 100:+.0f}% in the {y:g} years since its code last changed, {lr['then']['result'] * 100:+.0f}% on the coins that were big at the time"


def choose(lab, held, benched, day, R=RULES):
    """The bots that should hold a slot from tomorrow: [(board, bot, why)], and the good ones passed over: [(board, bot, why)]."""
    picks, over = [], []
    good = [(b, n, r) for b in BOARDS for n, r in lab.rows[b].items() if not_good_enough(n, r, R, key(b, n) in held) is None]
    for board, bot, r in sorted(good, key=lambda x: (key(x[0], x[1]) not in held, -x[2]["long_record"]["steady"], x[1])):
        k, fam = key(board, bot), r["long_record"].get("family")
        if benched.get(k, "") > day: over.append((board, bot, f"waiting until {benched[k]} after a loss")); continue
        if len(picks) >= R["slots"] or (board == "leverage" and sum(p[0] == board for p in picks) >= R["leverage_slots"]): over.append((board, bot, "no slot left")); continue
        same = next((p for p in picks if (fam and fam == (lab.rows[p[0]][p[1]]["long_record"].get("family")))
                     or together(lab.curve(board, bot), lab.curve(p[0], p[1]), day) > R["max_together"]), None)
        if same: over.append((board, bot, f"moves with {same[1]}")); continue
        picks.append((board, bot, why_in(r)))
    return picks, over


# ---- the record ----------------------------------------------------------------------------------------------------------------
def new_state(R=RULES):
    return {"schema": SCHEMA, "rules": R, "start_usd": R["start_usd"], "as_of": None, "ended": None, "cash": R["start_usd"], "slots": {}, "bench": {},
            "peak": R["start_usd"], "reviewed": "", "days": [], "decisions": [], "holding": None, "costs_paid": 0.0}


def value(st): return st["cash"] + sum(s["usd"] for s in st["slots"].values())


def apply(st, lab, dec, day):
    """Carry out a decision at 00:00 UTC on day: sell what goes, buy what comes, pay for both."""
    R = st["rules"]
    def pay(k, usd):
        board, bot = k.split(":", 1)
        try: c = usd * min(R["max_leverage"], lab.invested(board, bot, day)) * R["switch_cost"]
        except Exception: c = usd * R["switch_cost"]  # its trade list can't be read: as if it were fully invested
        st["costs_paid"] = round(st["costs_paid"] + c, 4)
        return c
    for x in dec["out"]:
        s = st["slots"].pop(x["key"], None)
        if s: st["cash"] += s["usd"] - (0 if s.get("stopped") else pay(x["key"], s["usd"]))
    total = value(st)
    for x in dec["in"]:
        lev = max(1.0, float(x.get("leverage") or 1))
        usd = min(st["cash"], total * R["slot_share"] / lev)
        if usd < 1: continue
        c = pay(x["key"], usd); st["cash"] -= usd
        st["slots"][x["key"]] = {"usd": usd - c, "from": day, "put_in": usd, "leverage": lev, "priced": day}


def mark(s, lab, k, day):
    """Bring one slot's value up to 00:00 UTC on day. A bot whose curve doesn't reach that far yet (its board is late, or its run
    timed out) keeps its last known value and is caught up by the first run that can. A bot the Lab stopped ends at its last value."""
    if s.get("stopped") or s["priced"] >= day: return
    board, bot = k.split(":", 1)
    try: c = lab.curve(board, bot)
    except Exception as e: print("::warning::curve not read:", k, repr(e)[:160]); return
    was = c.value(s["priced"])
    if not was: return
    now = c.value(day)
    if now is not None: s["usd"] *= now / was; s["priced"] = day
    elif stopped(lab.rows[board].get(bot)) and c.last is not None and c.last_day >= s["priced"]:
        s["usd"] *= float(c.last) / was; s["priced"], s["stopped"] = day, True


def settle(st, lab, upto, prices):
    """Work out every midnight after the last settled one, up to 00:00 on upto."""
    day = day_after(st["days"][-1]["day"]) if st["days"] else st["decisions"][0]["effective"]
    while day <= upto and not st["ended"]:
        for k, s in st["slots"].items(): mark(s, lab, k, day)
        for dec in st["decisions"]:
            if dec["effective"] == day and not dec.get("done"):
                apply(st, lab, dec, day); dec["done"] = True
                if dec.get("ends"): st["ended"] = {"day": day, "why": dec["ends"]}
        v = value(st); st["peak"] = max(st["peak"], v)
        st["days"].append({"day": day, "usd": round(v, 2), "cash": round(st["cash"], 2), "bots": sum(not s.get("stopped") for s in st["slots"].values()),
                           "holding_usd": holding(st, day, prices), "below_best": round(1 - v / st["peak"], 4)})
        late = [k for k, s in st["slots"].items() if s["priced"] < day]
        if late: st["days"][-1]["at_last_known_value"] = late
        day = day_after(day)


def holding(st, day, prices):
    """$1,000 put into equal parts of the Lab's 20 coins when the portfolio started, after the same 0.1% fee. None if the prices
    can't be read (filled in by the next run that can)."""
    if prices is None: return None
    first = st["decisions"][0]["effective"]
    try:
        rel = [prices[c][day] / prices[c][first] for c in COINS]
    except KeyError: return None
    return round(st["start_usd"] * (1 - 0.001) * sum(rel) / len(rel), 2)


def coin_prices(first, last, fetch=get):
    """Each coin's price at 00:00 UTC on each day from first to last (the daily candle's open)."""
    out = {}
    for c in COINS:
        k = fetch(f"{PRICES}?symbol={c}USDT&interval=1d&startTime={ms_of(first)}&endTime={ms_of(last)}&limit=1000")
        out[c] = {dt.datetime.fromtimestamp(x[0] / 1000, dt.timezone.utc).strftime("%Y-%m-%d"): float(x[1]) for x in k}
    return out


def decide(st, lab, day):
    """Apply the rules to day's results. One decision a day, written with its reasons, for 00:00 UTC tomorrow."""
    R = st["rules"]
    if st["ended"] or (st["decisions"] and st["decisions"][-1]["day"] >= day): return None
    first = not st["decisions"]
    fresh = {b: lab.day[b] == day for b in BOARDS}  # a board whose results are late changes nothing today
    if first and not all(fresh.values()): return None  # it starts on the first day both boards are in
    out = []
    if value(st) <= st["peak"] * (1 - R["portfolio_stop"]):
        why = f"the portfolio is {R['portfolio_stop'] * 100:g}% below its best value, so everything is sold and this record ends"
        dec = {"day": day, "effective": day_after(day), "review": False, "in": [], "passed_over": [], "ends": why,
               "out": [{"key": k, "bot": k.split(":", 1)[1], "board": k.split(":", 1)[0], "why": "the portfolio's own stop"} for k in st["slots"]]}
        st["decisions"].append(dec); return dec
    for k, s in st["slots"].items():
        board, bot = k.split(":", 1)
        if not fresh[board]: continue
        why = failing(lab.rows[board].get(bot)) or ("the Lab stopped it" if s.get("stopped") else None)
        if not why and s["usd"] <= s["put_in"] * (1 - R["slot_stop"]):
            why = f"its slot is down {R['slot_stop'] * 100:g}%"; st["bench"][k] = day_after(day, R["bench_days"])
        if why: out.append({"key": k, "bot": bot, "board": board, "why": why})
    monday = day_after(day, -((D(day).weekday() - R["review_weekday"]) % 7))  # the last one up to today: a review missed or late is made up
    review = first or st["reviewed"] < monday
    into, over = [], []
    if review and all(fresh.values()):
        st["reviewed"] = day
        gone = {x["key"] for x in out}
        held = {k for k in st["slots"] if k not in gone}
        picks, over = choose(lab, held, st["bench"], day, R)
        if first and not picks: return None  # it starts on the first day at least one bot passes
        want = {key(b, n) for b, n, _ in picks}
        why_over = {key(b, n): w for b, n, w in over}
        for k in sorted(held - want):
            b, n = k.split(":", 1)
            out.append({"key": k, "bot": n, "board": b, "why": why_over.get(k) or not_good_enough(n, lab.rows[b][n], R) or "it no longer passes"})
        for b, n, w in picks:
            if key(b, n) not in held and key(b, n) not in gone:
                into.append({"key": key(b, n), "bot": n, "board": b, "why": w, "leverage": float(lab.rows[b][n]["live"].get("leverage") or 1)})
    elif review:
        review = False  # one board is late: the review waits for the first day both are in
    dec = {"day": day, "effective": day_after(day), "review": bool(review), "in": into, "out": out,
           "passed_over": [{"bot": n, "board": b, "why": w} for b, n, w in over if key(b, n) not in {x["key"] for x in out}]}
    if first or into or out or review: st["decisions"].append(dec); return dec
    return None


def run(st, lab, prices=None, R=RULES):
    day = max(lab.day.values())
    if not day: raise ValueError("no results")
    if st is None or not st["decisions"]: st = new_state(R)  # the rules are frozen by the first decision
    if st["decisions"]:
        settle(st, lab, day, prices)
        for x in st["days"]:  # a day whose coin prices couldn't be read then
            if x["holding_usd"] is None: x["holding_usd"] = holding(st, x["day"], prices)
    if day >= st["rules"]["first_decision"]: decide(st, lab, day)
    if not st["decisions"]:  # before it starts: what the rules would pick on today's results, for the page
        picks, over = choose(lab, set(), {}, day, st["rules"])
        st["preview"] = {"day": day, "in": [{"bot": n, "board": b, "why": w, "leverage": float(lab.rows[b][n]["live"].get("leverage") or 1)} for b, n, w in picks],
                         "passed_over": [{"bot": n, "board": b, "why": w} for b, n, w in over]}
    st["as_of"] = day
    return st


def main(argv=None):
    p = argparse.ArgumentParser(); p.add_argument("out"); p.add_argument("--spot", required=True); p.add_argument("--leverage", required=True); p.add_argument("--prev")
    a = p.parse_args(argv)
    load = lambda f: json.load(open(f)) if f and os.path.exists(f) and os.path.getsize(f) else None
    lab, st = Lab(load(a.spot), load(a.leverage)), load(a.prev)
    prices = None
    if st and st["decisions"]:
        try: prices = coin_prices(st["decisions"][0]["effective"], max(lab.day.values()))
        except Exception as e: print("::warning::coin prices not read:", repr(e)[:200])
    st = run(st, lab, prices)
    json.dump(st, open(a.out, "w"), indent=1)
    d = st["days"][-1] if st["days"] else None
    print(f"portfolio: {('$%.2f on %s, %d bots, holding $%s' % (d['usd'], d['day'], d['bots'], d['holding_usd'])) if d else 'not started'}; decisions {len(st['decisions'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
