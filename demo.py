"""Analog Grant Watch prototype: normalize cross-chain events into agent alerts.
Offline demo of the proposed open-source tool (no live Analog API claim)."""
import json, hashlib

def normalize(ev):
    required = ["chain","tx","contract","event","value_usd","ts"]
    if any(k not in ev for k in required): raise ValueError("missing field")
    if ev["value_usd"] < 0: raise ValueError("negative value")
    key = hashlib.sha256(f'{ev["chain"]}:{ev["tx"]}:{ev["event"]}'.encode()).hexdigest()[:16]
    return {**ev, "id": key, "severity": "high" if ev["value_usd"]>=10000 else "normal"}

def dedupe(events):
    seen, out = set(), []
    for e in events:
        n = normalize(e)
        if n["id"] not in seen:
            seen.add(n["id"]); out.append(n)
    return out

if __name__ == "__main__":
    sample=[{"chain":"base","tx":"0xabc","contract":"0x1","event":"Transfer","value_usd":15000,"ts":1},
            {"chain":"base","tx":"0xabc","contract":"0x1","event":"Transfer","value_usd":15000,"ts":1},
            {"chain":"solana","tx":"sig1","contract":"prog","event":"Swap","value_usd":50,"ts":2}]
    print(json.dumps(dedupe(sample), indent=1))
