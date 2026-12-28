"""Recounts every number in this study from backtest-vs-forward.csv. Needs Python 3 and nothing else: python3 check_numbers.py"""
import csv, os
from statistics import mean, median

HERE = os.path.dirname(os.path.abspath(__file__))
num = lambda v: float(v) if v not in ("", None) else None


def ranks(v):
    order = sorted(range(len(v)), key=lambda i: v[i]); out = [0.0] * len(v); i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]: j += 1
        for k in range(i, j + 1): out[order[k]] = (i + j) / 2
        i = j + 1
    return out


def rank_correlation(a, b):
    a, b = ranks(a), ranks(b); ma, mb = mean(a), mean(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5


def numbers(path=os.path.join(HERE, "backtest-vs-forward.csv")):
    text = ("strategy", "source_repo", "joined", "backtest_from", "backtest_to", "forward_to", "stopped", "page")
    rows = [{k: v if k in text else num(v) for k, v in r.items()} for r in csv.DictReader(open(path))]
    b, f = "backtest_pct", "forward_pct"
    groups = {"lost more than 10%": [r for r in rows if r[b] < -10], "lost 0 to 10%": [r for r in rows if -10 <= r[b] <= 0], "made money": [r for r in rows if r[b] > 0]}
    out = {"bots": len(rows), "repos": len({r["source_repo"] for r in rows}), "up": sum(r[f] > 0 for r in rows), "stopped": sum(r["stopped"] == "yes" for r in rows),
           "link": round(rank_correlation([r[b] for r in rows], [r[f] for r in rows]), 2), "ahead of their coins": sum(r[f] > r["coins_during_forward_pct"] for r in rows),
           "coins during backtest": round(median(r["coins_during_backtest_pct"] for r in rows), 1), "coins during forward": round(median(r["coins_during_forward_pct"] for r in rows), 1)}
    for name, g in groups.items():
        t = [r for r in g if r["trades_opened_dec_6_to_20"]]
        out[name] = {"bots": len(g), "up": sum(r[f] > 0 for r in g), "up after order costs": sum(r["forward_after_order_costs_pct"] > 0 for r in g),
                     "middle backtest": round(median(r[b] for r in g), 1), "middle result": round(median(r[f] for r in g), 1), "worst": round(min(r[f] for r in g), 1), "best": round(max(r[f] for r in g), 1),
                     "middle invested": round(median(r["average_invested_pct"] for r in g), 1), "middle trades": median(r["forward_trades"] for r in g),
                     "traded in the rise": len(t), "up in the rise": sum(r["result_of_those_trades_pct"] > 0 for r in t)}
    good = groups["made money"]; out["link inside made money"] = round(rank_correlation([r[b] for r in good], [r[f] for r in good]), 2)
    t = [r for r in rows if r["trades_opened_dec_6_to_20"]]
    out["rise"] = {"traded": len(t), "up": sum(r["result_of_those_trades_pct"] > 0 for r in t), "best": round(max(r["result_of_those_trades_pct"] for r in t), 1),
                   "link": round(rank_correlation([r[b] for r in t], [r["result_of_those_trades_pct"] for r in t]), 2)}
    top = max(rows, key=lambda r: r[b]); won = max(rows, key=lambda r: r[f])
    out["best backtest"] = (top["strategy"], round(top[b], 1), round(top[f], 1))
    out["best forward"] = (won["strategy"], round(won[b], 1), round(won[f], 1), 1 + sum(r[b] > won[b] for r in rows))
    out["link, trades and result"] = round(rank_correlation([r["forward_trades"] for r in rows], [r[f] for r in rows]), 2)
    return out


if __name__ == "__main__":
    for k, v in numbers().items(): print(f"{k}: {v}")
