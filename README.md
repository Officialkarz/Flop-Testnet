# Flop-Testnet

Unofficial helper for **one** FLOP testnet agent wallet. It tries a faucet
claim, checks the fee and balance, then runs one paid inference session with
an independent miner. It is built so a complete beginner with zero coding
experience can run it by copying and pasting.

> Testnet only. Unofficial. No reward is promised. Read the code before
> using it with a key.

## Before you start — read this first

- Use **your existing** FLOP testnet wallet. Do not create extra wallets
  for this tool: one participant, one wallet, one score.
- This tool does **not** need a DID or any `.pem` file. Never put a DID
  file, seed phrase, or private key in this folder.
- **Never upload or share** your keystore JSON (for example `FLOP.json`)
  or `password.txt`. Anyone who copies **both** files can unlock your
  wallet. Both are blocked by `.gitignore`, but always check the file list
  before pushing to GitHub yourself.
- Default escrow is **4.4 FLOP**. If your balance is low, you may lower
  `escrow_flop` in `config.json` (for example to `1.0`) — but only to an
  amount at or above a miner's **live** minimum. Miner minimums change
  often, so a low escrow may find no miner willing to accept it.
- Vouchers are being recalculated by Flop Labs toward
  `min(escrow, actual compute × fixed price)`. A large escrow on a tiny
  prompt may earn little. This tool generates a different detailed prompt
  for every user and every run (from 17,280 topic/angle/format/focus
  combinations, with prompts you already used remembered in
  `prompt-state.txt` so you do not repeat your own) so the miner does
  real compute and users are not all sending the same message. No voucher
  amount is promised.
- Always do a **dry run first**. If a real run's outcome is unknown,
  **stop and check** — never run it again blindly and never pay twice.

## Step 1 — Install Python and Node.js (one time only)

1. Install **Python 3** from <https://www.python.org/downloads/>.
   On Windows, tick **"Add python.exe to PATH"** during installation.
2. Install **Node.js LTS** from <https://nodejs.org/>.
3. Close and reopen your terminal, then check both are installed:

```
python --version
node --version
```

Both commands should print a version number. If `python` is not found on
Windows, try `py --version` and use `py` instead of `python` below.

## Step 2 — Download and open the folder

1. Download this project as a ZIP from GitHub and unzip it.
2. Open the unzipped folder.
3. Open a terminal **inside that folder**:
   - Windows: right-click inside the folder and choose
     **"Open in Terminal"** (or hold Shift, right-click, and choose
     "Open PowerShell window here").
   - Linux/WSL: open a terminal and `cd` into the folder.

## Step 3 — Install the one dependency (one time only)

In that terminal, run:

```
npm install
```

Wait for it to finish. This creates a `node_modules` folder. You only
need to do this once.

## Step 4 — Put your wallet keystore in the folder

1. In your wallet app (for example Talisman or SubWallet), export the
   **keystore JSON** for your existing FLOP testnet account.
   This is a `.json` file — it is **not** your seed phrase.
2. Move that file into this folder and rename it to exactly:

```
FLOP.json
```

3. Never send this file to anyone and never upload it anywhere.

## Step 5 — Create password.txt

1. In this folder, create a plain text file named exactly:

```
password.txt
```

2. Put **only** your keystore password inside it — one line, nothing else.
3. Save and close it.

Warning: anyone who copies both `FLOP.json` and `password.txt` can
unlock the wallet. Keep this folder private.

## Step 6 — Create your config

Copy the example config to `config.json`:

Windows PowerShell:

```
Copy-Item config.example.json config.json
```

Linux/WSL:

```
cp config.example.json config.json
```

The default escrow is **4.4 FLOP**. If your balance is low, open
`config.json` in Notepad, change `"escrow_flop": 4.4` to a lower amount
you can afford (minimum `0.5`), and save. Remember the escrow must still
meet a miner's live minimum, or no session will settle.

## Step 7 — Dry run (spends nothing)

Run:

```
python flop_testnet.py
```

A dry run signs nothing, claims nothing, and spends nothing. It only
checks your files and shows the commands it *would* run.

Colours: **green** = SUCCESS, **red** = ERROR/STOP,
**yellow** = WARNING/DRY RUN, **cyan** = headings.

If you see a red ERROR, fix that one thing first (the message says what
is missing), then dry-run again. Do not skip to the real run.

## Step 8 — Real run (claims and spends)

Only after a clean dry run:

```
python flop_testnet.py --real
```

This will, in order:

1. Check the chain fee and stop if it is above the limit in your config.
2. Try one faucet claim. If the claim fails, it still checks your
   existing balance.
3. Stop if your balance is below the escrow plus a small fee buffer.
4. Try the miners in your config in order, using a newly generated
   detailed prompt, until one accepts or an outcome is unknown.

After it finishes, confirm settlement from your **balance/voucher
change**, not from the tool's message alone.

If the outcome is unknown or you see
`STOP: outcome not confirmed`, **do not run it again** until you have
checked your balance and channels. Never pay twice.

## Common problems

- **`First run: created config.json`** — normal, not an error. The tool
  copied the example config for you (default escrow 4.4).
- **`Missing password.txt`** — you skipped Step 5, or the file is named
  `password.txt.txt`. Turn on file extensions in Windows Explorer to check.
- **`Missing keystore file: FLOP.json`** — the keystore is not in this
  folder, or it has a different name. Rename it to exactly `FLOP.json`.
- **`python` is not recognised** — Python was not added to PATH.
  Reinstall Python with "Add python.exe to PATH" ticked, or use `py`.
- **`npm` is not recognised** — Node.js is not installed, or the terminal
  was open before you installed it. Close the terminal and open a new one.
- **Fee too high** — the tool stopped on purpose to protect you.
  Wait and try again later; fees move.
- **No live offer / no free capacity** — miners are busy or your escrow
  is below their live minimum. Wait, or raise the escrow if you can
  afford it. Do not keep firing repeatedly.

## Files in this project

- `flop_testnet.py` — the tool. Dry-run by default; `--real` claims/spends.
- `fee-check.mjs` — read-only fee estimate. No keys, no signing.
- `config.example.json` — example config, default escrow 4.4 FLOP.
- `config.test-low.json` — low-escrow example config (1.0 FLOP).
- `SECURITY.md` — the short security rules.
- `TODO.md` — known unfinished work.

Your local `FLOP.json`, `password.txt`, `config.json`, and
`prompt-state.txt` are **yours only** and are blocked by `.gitignore`.
