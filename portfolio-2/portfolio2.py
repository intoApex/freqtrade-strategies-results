#!/usr/bin/env python3
"""The second paper portfolio (January 2, 2027): one public $1,000 wallet with one slot for each KIND of trade, our own strategies included.
https://tradingagentstack.com/portfolio/

Why: readers on Reddit showed that the first portfolio's four bots are one bet. 111 of their 119 trades before it started were opened within an hour of
another one's. Its rule against copies compares daily results and can't see that. The first one (scripts/portfolio.py) isn't touched: its rules were promised to
stay as they are. It runs on next to this one, for comparison.

  python3 scripts/portfolio2.py portfolio2.json --spot strategy-lab.json --leverage strategy-lab-futures.json --own own-public.json --kinds config/bot-kinds.json [--prev old.json]

Runs in "Data tracks" after the Lab's results and our own strategies' public results (own-public.json: values by the day, no picks). The day works like the
first portfolio's: settle every midnight UTC that wasn't settled yet, once; then decide for the next midnight, with the reason, before it counts.

A kind is either one of our own strategies (its public value by the day) or all public bots of one kind that pass the first portfolio's entry rules, in equal
parts. What kind a bot is comes from what the coin had done before the bot bought it, in all its buys since 2022 (config/bot-kinds.json), not from its name.
Paper money. Not advice.
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import portfolio as one                                     # the first portfolio: its entry rules, its way of reading curves, its prices

day_after, key = one.day_after, one.key
RULES = {
    "version": "2", "start_usd": 1000.0,
    "most_per_kind": 0.25, "most_per_bot": 0.10, "bots_per_kind": 4,
    **{k: one.RULES[k] for k in ("min_long_days", "min_long_trades", "min_days", "max_together", "max_leverage", "switch_cost", "review_weekday")},
    "bot_stop": 0.10, "bot_bench_days": 30,                 # a public bot down 10% since it joined is dropped and waits 30 days
    "kind_stop": 0.25, "kind_bench_days": 60,               # a kind 25% below its best since it joined is out for 60 days
    "portfolio_stop": 0.20,
}
# In the order of the page. Trend followers among the public bots have no slot: picked by these rules on old prices (2023 to November 7, 2026) they turned
# $1,000 into $826 to $973, crash buyers into $1,468 to $1,524 and dip buyers into $1,277 to $1,430.
KINDS = [
    ("coins", {"name": "Twenty coins, ten up and ten down", "own": "twenty", "what": "Our own. Ten coins it expects to do better than the rest, ten it bets against. New list every Monday."}),
    ("crash", {"name": "Crash buyers", "bots": "crash", "what": "Public bots that buy right after a sharp fall."}),
    ("dip", {"name": "Dip buyers", "bots": "dip", "what": "Public bots that buy a short dip in a coin that has been rising."}),
    ("calendar", {"name": "A calendar rule for US funds", "own": "calendar", "what": "Our own. In US stock and bond funds on certain days only, in cash the rest of the time."}),
]
INFO = dict(KINDS)


def rules_in_words(R=RULES):
    pct = lambda x: f"{x * 100:g}%"
    return [
        ("One slot per kind of trade", "Crash buyers, dip buyers and each of our own strategies are kinds of their own. Public bots are sorted by what the coin had done before they bought it, in all their trades since "
                                       "2022, not by their names. However many bots of one kind pass, they share one slot."),
        ("What gets in", f"Public bots: up in our Strategy Lab after at least {R['min_days']} days, and up over at least {R['min_long_days'] // 365} years and {R['min_long_trades']} trades on prices newer than their code, on today's coins and on the "
                         f"coins that were big at the time. Our own strategies: good enough in a test on years they had never seen, and running on paper by the day. What failed is public too."),
        ("How much", f"Every kind gets an equal part of the wallet, at most {pct(R['most_per_kind'])}. Inside a kind up to {R['bots_per_kind']} bots share it in equal parts, the steadiest first and no two versions of the same bot, at most {pct(R['most_per_bot'])} "
                     "of the wallet each. What isn't filled stays in cash."),
        ("When it changes", "Every Monday all of this is checked again. When a kind or a bot joins or leaves, and on the first Monday of a month, every part is set back to its size. On any day, a bot goes if the Lab stops it or it fails a check."),
        ("When it cuts a loss", f"A bot down {pct(R['bot_stop'])} since it joined is dropped and waits {R['bot_bench_days']} days. A kind {pct(R['kind_stop'])} below its best since it joined is out for {R['kind_bench_days']} days. If the whole portfolio falls "
                                f"{pct(R['portfolio_stop'])} from its best value, everything is sold and this record ends. It stays public."),
        ("What it pays", f"Every result is after exchange fees and order costs, and for our coin list after the payments between buyers and sellers of futures. Joining, leaving and resizing cost another {pct(R['switch_cost'])} of what is bought or sold."),
        ("No looking back", "Changes are written down and published the day before they take effect. A day that has been counted is never changed."),
    ]


class Own:
    """Our strategies' public values at each midnight UTC (own-public.json gives the value after each day)."""
    def __init__(self, f):
        self.at, self.start, self.drop = {}, {}, {}
        for b in (f or {}).get("books") or []:
            s = b["starts"]; self.start[b["id"]] = s; self.at[b["id"]] = {s: float(f["start_usd"]), **{day_after(d[0]): float(d[1]) for d in b["days"]}}


class Sources:
    def __init__(self, lab, own, kinds): self.lab, self.own, self.kinds = lab, own, kinds
    def value(self, m, day):
        where, name = m.split(":", 1)
        return self.own.at.get(name, {}).get(day) if where == "own" else self.lab.curve(where, name).value(day)
    def invested(self, m, day):
        """The part of a member that is in trades: that much is bought or sold when it joins, leaves or is resized. Our own books count as all in."""
        where, name = m.split(":", 1)
        if where == "own": return 1.0
        try: return min(RULES["max_leverage"], self.lab.invested(where, name, day))
        except Exception: return 1.0
    def kind_of(self, row):
        sha = str(row.get("code_sha256"))[:12]; return (self.kinds["bots"].get(f"{sha}:{row['strategy']}") or {}).get("kind") or self.kinds["files"].get(sha)


# ---- what should be in it --------------------------------------------------------------------------------------------------------
def members(src, kind, held, bench, day, R):
    """[(member, why)] of one kind, and the public bots that pass but aren't taken, with the reason."""
    i = INFO[kind]; out, over = [], []
    if bench.get(kind, "") > day: return [], [(i["name"], f"waiting until {bench[kind]} after a loss")]
    if "own" in i:
        m = f"own:{i['own']}"; s = src.own.start.get(i["own"])   # once in, a day without a new value is no reason to go
        return ([(m, "good enough in a test on years it had never seen, and its paper record has started")], []) if m in held or (s and s <= day_after(day) and src.own.at[i["own"]].get(max(day, s))) else ([], [])
    def no(b, n, r): w = one.not_good_enough(n, r, R, key(b, n) in held); return None if w == "no result today" and key(b, n) in held else w   # nor is one day the Lab had no result
    good = [(b, n, r) for b in one.BOARDS for n, r in src.lab.rows[b].items() if src.kind_of(r) == i["bots"] and no(b, n, r) is None]
    for b, n, r in sorted(good, key=lambda x: (key(x[0], x[1]) not in held, -x[2]["long_record"]["steady"], x[1])):
        k, fam = key(b, n), r["long_record"].get("family")
        if bench.get(k, "") > day: over.append((n, f"waiting until {bench[k]} after a loss")); continue
        if len(out) >= R["bots_per_kind"]: over.append((n, "no place left in its kind")); continue
        same = next((m for m, _ in out for bb, nn in [m.split(":", 1)] if (fam and fam == src.lab.rows[bb][nn]["long_record"].get("family")) or one.together(src.lab.curve(b, n), src.lab.curve(bb, nn), day) > R["max_together"]), None)
        if same: over.append((n, f"moves with {same.split(':', 1)[1]}")); continue
        out.append((k, one.why_in(r)))
    return out, over


def sizes(want, R):
    """{member: part of the wallet} for {kind: [members]}."""
    n = sum(bool(v) for v in want.values()); part = min(R["most_per_kind"], 1 / n) if n else 0; out = {}
    for k, v in want.items():
        for m in v: out[m] = part if m.startswith("own:") else min(part / len(v), R["most_per_bot"])
    return out


# ---- the record ------------------------------------------------------------------------------------------------------------------
def new_state(R=RULES):
    return {"schema": 2, "rules": R, "start_usd": R["start_usd"], "as_of": None, "ended": None, "cash": R["start_usd"], "slots": {}, "kinds": {}, "bench": {}, "peak": R["start_usd"], "reviewed": "", "days": [], "decisions": [], "costs_paid": 0.0}


def value(st): return st["cash"] + sum(s["usd"] for s in st["slots"].values())
def of_kind(st, k): return [m for m, s in st["slots"].items() if s["kind"] == k]


def mark(st, src, day):
    """Every member to its value at 00:00 UTC on day, and each kind's result since it joined. One whose value isn't there yet keeps its last one and is caught up later."""
    for k in list(st["kinds"]):
        mine = of_kind(st, k); was = sum(st["slots"][m]["usd"] for m in mine)
        for m in mine:
            s = st["slots"][m]
            if s.get("stopped") or s["priced"] >= day: continue
            try: a, b = src.value(m, s["priced"]), src.value(m, day)
            except Exception as e: print("::warning::not read:", m, repr(e)[:140]); continue
            if a and b is not None: s["usd"] *= b / a; s["since"] *= b / a; s["priced"] = day
            elif not m.startswith("own:"):
                board, bot = m.split(":", 1); c = src.lab.curve(board, bot)
                if one.stopped(src.lab.rows[board].get(bot)) and c.last is not None and c.last_day >= s["priced"] and a: s["usd"] *= float(c.last) / a; s["since"] *= float(c.last) / a; s["priced"], s["stopped"] = day, True
        q = st["kinds"][k]
        if was > 0: q["since"] *= sum(st["slots"][m]["usd"] for m in mine) / was; q["best"] = max(q["best"], q["since"])


def apply(st, src, dec, day):
    """A decision at 00:00 UTC on day: everything goes to its new size, and what is bought or sold on the way is paid for."""
    R, total, cost = st["rules"], value(st), 0.0; new = {} if dec.get("ends") else dec["sizes"]; kind = {m: k for k, v in dec["want"].items() for m in v}
    for m in [*st["slots"], *(x for x in new if x not in st["slots"])]:
        s = st["slots"].get(m); a, b = s["usd"] if s else 0.0, new.get(m, 0.0) * total
        if not (s and s.get("stopped")): cost += abs(b - a) * src.invested(m, day) * R["switch_cost"]
        if b <= 0: st["slots"].pop(m, None); continue
        if s: s["usd"] = b
        else: st["slots"][m] = {"kind": kind[m], "usd": b, "from": day, "since": 1.0, "priced": day}
    for k in [k for k in st["kinds"] if not of_kind(st, k)]: del st["kinds"][k]
    for k in sorted({s["kind"] for s in st["slots"].values()} - set(st["kinds"])): st["kinds"][k] = {"from": day, "since": 1.0, "best": 1.0}
    st["cash"] = total - sum(s["usd"] for s in st["slots"].values()) - cost; st["costs_paid"] = round(st["costs_paid"] + cost, 4)
    if st["cash"] < 0:                                       # everything is in use: the costs come out of every part alike
        f = 1 + st["cash"] / sum(s["usd"] for s in st["slots"].values()); st["cash"] = 0.0
        for s in st["slots"].values(): s["usd"] *= f


def settle(st, src, upto, prices):
    day = day_after(st["days"][-1]["day"]) if st["days"] else st["decisions"][0]["effective"]
    while day <= upto and not st["ended"]:
        mark(st, src, day)
        for dec in st["decisions"]:
            if dec["effective"] == day and not dec.get("done"):
                apply(st, src, dec, day); dec["done"] = True
                if dec.get("ends"): st["ended"] = {"day": day, "why": dec["ends"]}
        v = value(st); st["peak"] = max(st["peak"], v); late = [m for m, s in st["slots"].items() if s["priced"] < day]
        st["days"].append({"day": day, "usd": round(v, 2), "cash": round(st["cash"], 2), "kinds": len(st["kinds"]), "holding_usd": one.holding(st, day, prices), "below_best": round(1 - v / st["peak"], 4),
                           "by_kind": {k: round(q["since"] - 1, 5) for k, q in st["kinds"].items()}, **({"at_last_known_value": late} if late else {})})
        day = day_after(day)


def decide(st, src, day):
    R, first, out = st["rules"], not st["decisions"], []
    if st["ended"] or (st["decisions"] and st["decisions"][-1]["day"] >= day): return None
    if any(src.lab.day[b] != day for b in one.BOARDS): return None           # a board that is late changes nothing: tomorrow's run makes up for it
    if value(st) <= st["peak"] * (1 - R["portfolio_stop"]):
        why = f"the portfolio is {R['portfolio_stop'] * 100:g}% below its best value, so everything is sold and this record ends"
        st["decisions"].append({"day": day, "effective": day_after(day), "want": {}, "sizes": {}, "in": [], "out": [{"member": m, "kind": s["kind"], "why": "the portfolio's own stop"} for m, s in st["slots"].items()], "ends": why}); return st["decisions"][-1]
    for k, q in st["kinds"].items():
        if q["since"] <= q["best"] * (1 - R["kind_stop"]): st["bench"][k] = day_after(day, R["kind_bench_days"]); out += [(m, f"its kind is {R['kind_stop'] * 100:g}% below its best") for m in of_kind(st, k)]
    for m, s in st["slots"].items():
        if m.startswith("own:") or m in {x for x, _ in out}: continue
        b, n = m.split(":", 1); why = one.failing(src.lab.rows[b].get(n)) or ("the Lab stopped it" if s.get("stopped") else None)
        if not why and s["since"] <= 1 - R["bot_stop"]: why = f"it is down {R['bot_stop'] * 100:g}% since it joined"; st["bench"][m] = day_after(day, R["bot_bench_days"])
        if why: out.append((m, why))
    monday = day_after(day, -((one.D(day).weekday() - R["review_weekday"]) % 7)); review = first or st["reviewed"] < monday; gone = {m for m, _ in out}; held = [m for m in st["slots"] if m not in gone]; reasons, over = {}, []
    if review:
        want = {}
        for k, _ in KINDS:
            got, no = members(src, k, held, st["bench"], day, R); want[k] = [m for m, _ in got]; reasons.update(got); over += [{"what": a, "kind": k, "why": w} for a, w in no]
        want = {k: v for k, v in want.items() if v}
        if first and len(want) < 2: return None               # it starts on the first day two different kinds are ready
        for m in held:
            if any(m in v for v in want.values()): continue
            b, n = m.split(":", 1); out.append((m, next((x["why"] for x in over if x["what"] == n), None) or (one.not_good_enough(n, src.lab.rows[b][n], R, True) if b in one.BOARDS and n in src.lab.rows[b] else None) or "it no longer passes"))
        st["reviewed"] = day
    else:
        want = {}
        for m in held: want.setdefault(st["slots"][m]["kind"], []).append(m)
    into = [m for v in want.values() for m in v if m not in st["slots"]]; resize = review and not first and int(monday[8:]) <= 7   # the first Monday of a month
    if not (first or into or out or resize): return None
    st["decisions"].append({"day": day, "effective": day_after(day), "want": want, "sizes": {m: round(x, 6) for m, x in sizes(want, R).items()}, "in": [{"member": m, "kind": next(k for k, v in want.items() if m in v), "why": reasons[m]} for m in into],
                            "out": [{"member": m, "kind": st["slots"][m]["kind"], "why": w} for m, w in out], "passed_over": over if review else [], **({"resized": True} if resize and not (into or out) else {})})
    return st["decisions"][-1]


def run(st, src, prices=None, R=RULES):
    day = max(src.lab.day.values())
    if not day: raise ValueError("no results")
    if st is None or not st["decisions"]: st = new_state(R)   # the rules are frozen by the first decision
    if st["decisions"]:
        settle(st, src, day, prices)
        for x in st["days"]:
            if x["holding_usd"] is None: x["holding_usd"] = one.holding(st, x["day"], prices)
    decide(st, src, day); st["as_of"] = day; return st


def main(argv=None):
    p = argparse.ArgumentParser(); p.add_argument("out"); [p.add_argument(f"--{x}", required=x != "prev") for x in ("spot", "leverage", "own", "kinds", "prev")]; a = p.parse_args(argv)
    load = lambda f: json.load(open(f)) if f and os.path.exists(f) and os.path.getsize(f) else None
    own, kinds, st = load(a.own), load(a.kinds), load(a.prev)
    if not own or not kinds: print("::warning::our own strategies' results or the kinds aren't there: nothing written"); return 1
    src = Sources(one.Lab(load(a.spot), load(a.leverage)), Own(own), kinds); prices = None
    if st and st["decisions"]:
        try: prices = one.coin_prices(st["decisions"][0]["effective"], max(src.lab.day.values()))
        except Exception as e: print("::warning::coin prices not read:", repr(e)[:200])
    st = run(st, src, prices); json.dump(st, open(a.out, "w"), indent=1); d = st["days"][-1] if st["days"] else None
    print("portfolio 2:", f"${d['usd']:.2f} on {d['day']}, {d['kinds']} kinds, holding ${d['holding_usd']}" if d else "picked" if st["decisions"] else "not started", "| decisions", len(st["decisions"]), {k: v for k, v in (st["decisions"][-1]["want"] if st["decisions"] else {}).items()})
    return 0


if __name__ == "__main__": sys.exit(main())
