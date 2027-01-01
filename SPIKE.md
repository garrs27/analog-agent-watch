# Analog API spike (1 Jan 2027, docs.analog.one)

## Analog Watch (data querying)
- SDK: `npm i @analog-labs/timegraph-js` (Node.js + web).
- GraphQL endpoint (testnet): `https://timegraph.testnet.analog.one/graphql`
- Auth: Substrate-based wallet required. `keygen` from the SDK creates an API
  key + session key signed by the wallet (`@polkadot/extension-dapp` on web,
  `@polkadot/keyring` on Node), or the built-in Session Key Generator toolkit.
- Client: `new TimegraphClient({ url, sessionKey })`; then
  `user.create({address})`, `apiKey.certify({cert})`, query published Views via
  `view.data(...)`, list artifacts via `fn.subgraph(...)` / `view.subgraph(...)`.
- Note: Watch Portal itself does not permit direct GraphQL querying; use the
  SDK or GraphQL IDE with a session key.
- Implication for M1: connector needs a team Substrate wallet + session key
  before live queries; normalization/dedupe/rules layers are chain-agnostic and
  already prototyped offline in this repo.

## Analog GMP (cross-chain messaging)
- Source contract calls Gateway `submitMessage(dest, destNetwork, gasLimit,
  payload)` paying the fee in `msg.value`; fee estimated first via
  `estimateMessageCost(network, messageSize, gasLimit)`.
- Destination contract implements `IGmpReceiver.onGmpReceived(id, network,
  source, nonce, payload)`.
- Fee = destination execution + protocol/network fee + Chronicle relayer
  compensation, paid once in the source chain's native token.
- Implication for M3: example needs gateway addresses + network IDs per chain
  pair and a small native-token float on the source chain for the demo tx.

Sources: docs.analog.one — Watch Quickstart, Querying Data, GMP Getting
Started, Fee Management, Architectural Components (read 1 Jan 2027).
