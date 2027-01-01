# Analog Agent Watch

Cross-chain event alerts for AI agents, built on Analog Watch + Analog GMP.
MIT open source. Grant proposal: **$8,500 in stablecoins**, milestone-based
(Analog Grant Program, infrastructure/application track).

## Problem
AI agents operating across chains cannot reliably watch contract events on
multiple networks: each chain has different RPCs, event formats and finality,
so agent builders rebuild fragile polling/alerting per chain and miss or
duplicate events.

## Solution (8 weeks)
1. **Watch connector** (TypeScript + Python) querying Analog Watch
   (`@analog-labs/timegraph-js`, GraphQL) and normalizing cross-chain contract
   events into one schema — `chain, tx, contract, event, value_usd, ts` — with
   idempotent dedupe IDs (`demo.py` is the working normalizer/dedupe core).
2. **Alert rules engine**: thresholds + allowlists, delivery to webhook/Telegram
   (`rules.py`).
3. **GMP example**: an agent on chain A reacts to a verified event from chain B
   via the Analog Gateway (`submitMessage` / `estimateMessageCost`,
   `IGmpReceiver.onGmpReceived`), with demo tx hashes.
4. **Docs + example agent** so any builder adds cross-chain awareness in <1 hour.

## Milestones
| # | Deliverable | Amount |
|---|---|---|
| M1 | Watch connector + normalized schema + tests, public repo | $3,200 |
| M2 | Rules engine + webhook/Telegram delivery, live demo | $2,400 |
| M3 | GMP cross-chain reaction example with tx proof + docs | $1,600 |
| M4 | 10 external builder tests (Indonesia/SEA), fixes, MIT release + demo video | $1,300 |
| | **Total** | **$8,500** |

## Status / honesty note
Prototype stage. `demo.py` + `rules.py` run offline today (normalization,
dedupe, rule matching, webhook payload). Live Analog Watch querying requires a
Substrate wallet session key via the Watch SDK keygen (see `SPIKE.md`) — that
integration is Milestone 1, not claimed as done. No token, no equity ask.

## Run
```bash
python3 demo.py        # normalized, deduplicated sample events
python3 test_all.py    # QC tests
```

## Team
Garrs27 (Indonesia) — solo builder operating an AI-agent team daily; we dogfood
agent alerting in production workflows.

## Success metrics
Public repo with passing tests, 3 external projects integrating, 1,000
deduplicated events processed in demo, docs + video published.
