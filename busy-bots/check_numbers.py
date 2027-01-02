"""Recounts every number in this study from busy-bots.csv. Needs Python 3 and nothing else: python3 check_numbers.py"""
import csv, os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = [("3 times a day or more", 3, 1e9), ("Once or twice a day", 1, 3), ("Every 1 to 3 days", .3, 1), ("Less often", 0, .3)]


def read(path=os.path.join(HERE, "busy-bots.csv")):
    num = lambda v: float(v) if v != "" else None; text = ("strategy", "source_repo", "candles", "from", "run", "page")
    return [{k: v if k in text else num(v) for k, v in r.items()} for r in csv.DictReader(open(path))]


def numbers(path=os.path.join(HERE, "busy-bots.csv")):
    R = read(path); up = lambda v, k="result_pct": sum(r[k] > 0 for r in v); usd = lambda v: round(1000 + 10 * median(r["result_pct"] for r in v))
    busy, slow = [r for r in R if r["trades_per_day"] >= 1], [r for r in R if r["trades_per_day"] < 1]; ahead = lambda v: sum(r["result_pct"] > r["holding_the_coins_pct"] for r in v)
    out = {"bots": len(R), "projects": len({r["source_repo"] for r in R}), "trades": int(sum(r["trades"] for r in R)), "minute by minute": sum(r["run"] == "minute by minute" for r in R), "busy": (up(busy), len(busy)), "slow": (up(slow), len(slow)),
           "ahead of holding": {"busy": (ahead(busy), len(busy)), "slow": (ahead(slow), len(slow))}, "holding, middle": round(median(r["holding_the_coins_pct"] for r in R)),
           "how often": {n: {"bots": len(g), "made money": up(g), "middle": usd(g), "ahead of holding": ahead(g)} for n, lo, hi in ROWS for g in [[r for r in R if lo <= r["trades_per_day"] < hi]]}}
    q = [r for r in R if r["result_pct_at_0.2"] is not None]; b2, s2 = [r for r in q if r["trades_per_day"] >= 1], [r for r in q if r["trades_per_day"] < 1]
    out["counted again"] = {"bots": len(q), **{c: {"busy": (up(b2, k), len(b2)), "slow": (up(s2, k), len(s2))} for c, k in (("0.4%", "result_pct"), ("0.2%", "result_pct_at_0.2"), ("nothing", "result_pct_without_costs"))}}
    for c in ("5m", "1d"): out[f"candles {c}"] = {n: (up(g), len(g)) for n, g in (("busy", [r for r in busy if r["candles"] == c]), ("slow", [r for r in slow if r["candles"] == c]))}
    x = next(r for r in R if r["strategy"] == "PivotChaikinStrategy"); f = lambda k: 1000 + 10 * x[k]
    out["the $11 million bot"] = {"trades": int(x["trades"]), "days": int(x["days"]), "free": round(f("result_pct_without_costs")), "with the exchange fee": round(f("result_pct_at_0.2"), 2),
                                  "earned per trade before costs, %": round(((f("result_pct_without_costs") / 1000) ** (1 / x["trades"]) - 1) / .2 * 100, 2)}
    return out


if __name__ == "__main__":
    for k, v in numbers().items(): print(f"{k}: {v}")
