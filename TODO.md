# TODO

- [ ] Recovery checker: find stuck channels for the single wallet
- [ ] Show channel state in colour: green settled, yellow waiting, red stuck/error
- [ ] PendingAck past deadline: expireForceOpen refund
- [ ] Open zero-turn past deadline: timeout refund
- [ ] Never refund a settled channel or a channel with recorded inference
- [ ] After refund confirms, allow firing again
- [ ] Test recovery on PC before any GitHub decision
- [ ] Later: optional SOCKS5/proxy support, dedicated static IP only, user-configured, off by default
- [ ] Public miner rule: only list miners whose live minimum escrow is <= user escrow; remove/ban miners above range (example 6.5)
- [ ] Before public upload: search for lower-minimum miners so people with little FLOP can settle
- [ ] URGENT before next deploy: Flop Labs announced 2026-12-09 vouchers become min(escrow, actual compute × fixed price), CORRECTED 2026-12-09 night: past vouchers ARE being recalculated and balances brought in line. The tiny prompt was replaced with unique detailed prompts generated per user/run (17,280 combinations; used-prompt hashes in prompt-state.txt). Still unverified: fixed price / compute measure / deploy time. Do not fire large escrow on a tiny prompt; prompt and escrow must be matched to real compute.
- [x] Before sharing: add a simple step-by-step setup guide (done 2026-12-10, in README.md) for complete newbies covering Node.js, Python, exporting FLOP.json, password.txt, config copy, npm install, dry-run, and real run

- Matt code review 2026-12-10: adopt recovery state machine (discover stuck channels, confirm on-chain, state-specific refund, never finalize Open), miner cooldown, and faucet retry_after backoff. Do not copy hardcoded sslip.io picker/RPC, new-wallet flow, fixed prompt, or auto-raising escrow.
