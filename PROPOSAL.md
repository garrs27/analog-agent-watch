# Analog Grant Application — paste-ready (form: analog.one/grant-program)
Applicant: Garrs27 (Indonesia, solo builder, AI-agent team) — garrfreelance@gmail.com
Project: Analog Agent Watch — cross-chain event alerts for AI agents via Analog Watch/GMP
Type: Application / Infrastructure grant. Requested: $8,500 in stablecoins, milestone-based.
Repo (MIT, prototype + tests passing): https://github.com/garrs27/analog-agent-watch

Problem: AI agents operating across chains cannot reliably watch contract events on
multiple networks: each chain has different RPCs, event formats and finality, so agent
builders rebuild fragile polling/alerting per chain and miss or duplicate events.

Solution (8 weeks, MIT open source): (1) Watch connector library (TypeScript+Python)
querying Analog Watch (@analog-labs/timegraph-js GraphQL) and normalizing cross-chain
contract events into one schema (chain, tx, contract, event, value_usd, ts) with
idempotent dedupe IDs; (2) alert rules engine (thresholds, allowlists) delivering to
webhook/Telegram; (3) GMP example: an agent on chain A reacts to a verified event from
chain B via Gateway submitMessage/estimateMessageCost + IGmpReceiver.onGmpReceived,
with demo tx hashes; (4) docs + example agent so any builder adds cross-chain
awareness in <1 hour. API spike already done (SPIKE.md): Watch needs a Substrate
wallet session key via SDK keygen — that integration is Milestone 1, not claimed done.

Milestones: M1 $3,200 connector+schema+tests, public repo. M2 $2,400 rules engine +
webhook/Telegram delivery, live demo. M3 $1,600 GMP reaction example + tx proof + docs.
M4 $1,300 10 external builder tests (Indonesia/SEA), fixes, MIT release + demo video.
Total $8,500 (<$10,000). Payment requested in stablecoins per milestone.
Success: public repo passing tests, 3 external integrations, 1,000 deduped events in
demo, docs+video published. No token, no equity ask, fully open source.
