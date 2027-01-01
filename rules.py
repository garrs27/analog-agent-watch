"""Alert rules engine: match normalized events, build webhook payloads."""
import json

def matches(ev, rule):
    if rule.get("chains") and ev["chain"] not in rule["chains"]:
        return False
    if rule.get("events") and ev["event"] not in rule["events"]:
        return False
    if rule.get("contracts") and ev["contract"] not in rule["contracts"]:
        return False
    if ev["value_usd"] < rule.get("min_value_usd", 0):
        return False
    return True

def evaluate(events, rules):
    alerts = []
    for ev in events:
        for rule in rules:
            if matches(ev, rule):
                alerts.append({"rule": rule["name"], "event_id": ev["id"],
                               "severity": ev["severity"], "event": ev})
    return alerts

def webhook_payload(alert):
    ev = alert["event"]
    text = (f"[{alert['severity'].upper()}] {ev['event']} on {ev['chain']} "
            f"${ev['value_usd']:,.0f} tx={ev['tx']} (rule: {alert['rule']})")
    return {"text": text, "alert": alert}

if __name__ == "__main__":
    from demo import dedupe
    sample = [{"chain": "base", "tx": "0xabc", "contract": "0x1",
               "event": "Transfer", "value_usd": 15000, "ts": 1},
              {"chain": "solana", "tx": "sig1", "contract": "prog",
               "event": "Swap", "value_usd": 50, "ts": 2}]
    rules = [{"name": "whale-transfer", "events": ["Transfer"],
              "min_value_usd": 10000}]
    print(json.dumps([webhook_payload(a) for a in evaluate(dedupe(sample), rules)],
                     indent=1))
