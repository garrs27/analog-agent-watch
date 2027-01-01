from demo import normalize, dedupe
from rules import evaluate, webhook_payload

ev = {"chain": "base", "tx": "0xabc", "contract": "0x1", "event": "Transfer",
      "value_usd": 15000, "ts": 1}
assert normalize(ev)["severity"] == "high"
assert normalize({**ev, "value_usd": 5})["severity"] == "normal"
assert len(dedupe([ev, ev])) == 1
try:
    normalize({"chain": "x"}); assert False
except ValueError:
    pass
try:
    normalize({**ev, "value_usd": -1}); assert False
except ValueError:
    pass
budget = [3200, 2400, 1600, 1300]
assert sum(budget) == 8500 and sum(budget) < 10000
rules = [{"name": "whale", "events": ["Transfer"], "min_value_usd": 10000}]
alerts = evaluate(dedupe([ev, {**ev, "tx": "0xdef", "value_usd": 10}]), rules)
assert len(alerts) == 1 and alerts[0]["rule"] == "whale"
assert "WHALE" not in webhook_payload(alerts[0])["text"]
assert webhook_payload(alerts[0])["text"].startswith("[HIGH] Transfer on base")
print("QC PASS 9/9 budget=8500 (<10000 no-call threshold)")
