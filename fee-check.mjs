// fee-check.mjs — read-only chain fee estimate for flop_daily.py
// Prints the estimated fee (partialFee) for a small transfer, in FLOP.
// Needs @polkadot/api in node_modules next to this file (already there
// on the XPS for refund-channel.mjs). No keys, no signing — read-only.
import { ApiPromise, WsProvider } from "@polkadot/api";
import { readFileSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Read the user's own public address from config.json ("wallet_address")
// or from the keystore JSON's "address" field. Public address only:
// no password, no signing, nothing spent.
const BASE = dirname(fileURLToPath(import.meta.url));
function readJson(name) {
  const path = join(BASE, name);
  if (!existsSync(path)) return null;
  try { return JSON.parse(readFileSync(path, "utf8")); } catch { return null; }
}
const cfg = readJson("config.json") || {};
const keystore = readJson(cfg.keystore || "FLOP.json") || {};
const ADDR = cfg.wallet_address || keystore.address;
if (!ADDR) {
  console.error("STOP: no wallet address found. Put FLOP.json in this folder or set wallet_address in config.json.");
  process.exit(1);
}

const api = await ApiPromise.create({
  provider: new WsProvider("wss://testnet.flop.network"),
});

const genesis = api.genesisHash.toHex();
const EXPECTED = "0x918abd58fb16306b30ef3886514cfaebffecb4de43e82b6f8ec4795c43cfd800";
if (genesis !== EXPECTED) {
  console.error(`STOP: wrong chain (genesis ${genesis}).`);
  await api.disconnect();
  process.exit(1);
}

const info = await api.tx.balances
  .transferKeepAlive(ADDR, 1000000000000000000n)
  .paymentInfo(ADDR);
const head = await api.rpc.chain.getFinalizedHead();
const hdr = await api.rpc.chain.getHeader(head);

console.log(`partialFee (FLOP): ${Number(BigInt(info.partialFee.toString())) / 1e18}`);
console.log(`finalized block: ${hdr.number.toNumber()}`);

await api.disconnect();
process.exit(0);
