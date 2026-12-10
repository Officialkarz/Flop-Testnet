# Flop-Testnet

A simple tool for **one** FLOP testnet wallet. It does three things for you:

1. Tries to claim free test FLOP from the faucet (the free FLOP tap).
2. Checks the network fee and your balance.
3. Pays a miner's AI to answer one detailed question.

You do not need to know coding. Just follow the steps and copy-paste.

> Testnet only. This is not an official Flop Labs tool. No reward is
> promised.

## In one minute

1. The faucet gives your wallet free test FLOP.
2. This tool pays a miner's AI to answer one detailed question.
3. When that payment settles, you earn vouchers (points), and
   spending unlocks your next faucet claim.
4. You run one command. The tool does the rest and tells you in
   plain English what happened.

## Before you start — read this first

- You need a computer and a FLOP testnet wallet that already has
  some test FLOP, or can claim it. This tool does not create a wallet
  for you.

- Use the **same wallet you already use** for FLOP testnet. Do not make
  extra wallets for this tool. One person, one wallet.
- Never put your **seed words** (the 12 or 24 secret words) in this
  folder. This tool never needs them.
- Never send or upload these two files to anyone:
  - `FLOP.json` — your wallet file
  - `password.txt` — the password that opens it

  Anyone who gets **both** files can open your wallet.
- The tool pays **4.4 FLOP** for one question by default. If your
  balance is low, you can lower that amount in Step 6. But each miner
  has a lowest price it will accept, and that price changes often.
  If your amount is too low, no miner will accept it.
- Flop Labs is changing how vouchers (your points) are counted.
  Paying a lot for a tiny question may earn very little. So this tool
  writes a different detailed question for every person, every run.
  Nobody sends the same question, and you will not repeat your own.
  No voucher amount is promised.
- If you are not sure whether a run worked, **stop and check first**.
  Do not run it again. Never pay twice for the same thing.

## Step 1 — Install Python and Node.js (one time only)

These are two free programs the tool needs to run.

1. Install **Python 3** from <https://www.python.org/downloads/>.
   On Windows, tick **"Add python.exe to PATH"** while installing.
   That tick is what lets your computer find Python later.
2. Install **Node.js** from <https://nodejs.org/>.
   Pick the version marked **LTS** (the stable one).
3. Close your terminal and open it again. A terminal is the black
   window where you type commands. Then check both programs work:

```
python --version
node --version
```

Each line should show a version number. If `python` is not found on
Windows, try `py --version` and use `py` instead of `python` below.

## Step 2 — Download the tool and open a terminal in its folder

A **terminal** is the window where you type commands. This tool runs
from the terminal, so this step is very important. Take it slowly.

1. On GitHub, click the green **Code** button, then **Download ZIP**.
   The file `Flop-Testnet-main.zip` downloads to your computer,
   usually into your **Downloads** folder.
2. Extract (unzip) it. Do not try to run the tool from inside the ZIP.

   **Windows:**
   - Open your **Downloads** folder.
   - Right-click `Flop-Testnet-main.zip`.
   - Choose **Extract All**, then click **Extract**.
   - A new folder called `Flop-Testnet-main` appears. Open it.

   **Linux/WSL:** right-click the ZIP and choose **Extract Here**,
   or run `unzip Flop-Testnet-main.zip` in a terminal.

3. Inside the extracted folder you should see files like
   `flop_testnet.py`, `config.json`, and `password.txt`.
   If you only see another folder with the same name, open that
   inner folder too — the files are in there.
4. Open a terminal **inside that folder**. It must be inside this
   folder, not somewhere else on your computer.

   **Windows (easiest way):**
   - Open the unzipped folder in File Explorer.
   - Click in the address bar at the top of the window (where the
     folder path is shown).
   - Type `powershell` and press **Enter**.
   - A blue or black window opens. That is your terminal, and it is
     already inside the right folder.

   **Windows (other way):** right-click on empty space inside the
   folder and choose **"Open in Terminal"**.

   **Linux/WSL:** open a terminal and go into the folder with `cd`,
   for example `cd ~/Downloads/Flop-Testnet-main`.

5. Check you are in the right folder. Type this and press **Enter**:

   - Windows: `dir`
   - Linux/WSL: `ls`

   You should see `flop_testnet.py` in the list. If you do not see
   it, you are in the wrong folder. Close the terminal and do
   step 4 again from inside the extracted folder.

**How to use the terminal:**

- Copy a command from this guide, click in the terminal window, and
  paste with **Ctrl + V** (on some Windows terminals, right-click
  pastes instead).
- Press **Enter** to run the command.
- Then wait. Do not close the window while it is working.
- When it finishes, it shows a new line where you can type again.
- Keep this same terminal open for all the steps below. If you close
  it, just open it again the same way, inside the folder.

## Step 3 — Install the helper package (one time only)

In that terminal, type this and press Enter:

```
npm install
```

Wait for it to finish. It downloads one small helper the tool needs
and creates a folder called `node_modules`. You only do this once.

## Step 4 — Put your wallet file in the folder

First, export your wallet file from your wallet app. Use the steps
for your app:

**Talisman**

1. Open Talisman and open your FLOP testnet account.
2. Choose **Export as JSON**.
3. Set a password for the file when it asks. Remember this password —
   you will type it in Step 5.
4. Save the downloaded file.

**SubWallet**

1. Open SubWallet and click your account name.
2. Click the icon beside your FLOP account.
3. Open **Account details**, then choose **Export**.
4. Enter your SubWallet password.
5. Choose **JSON file** and export/download it. Remember the password
   for this file — you will type it in Step 5.

Then, for both apps:

1. Move the downloaded file into this folder.
2. Rename it to exactly:

```
FLOP.json
```

3. Check the name carefully. It must not be `FLOP.json.json`.
   On Windows, turn on **File name extensions** in File Explorer
   (View menu) so you can see the full name.
4. Never send this file to anyone. Never upload it anywhere.

This file is your wallet file. It is **not** your seed words.

## Step 5 — Put your password in password.txt (already created for you)

`password.txt` is already in the folder, empty. You do **not** need to
create it.

1. Open `password.txt` in Notepad.
2. Type **only** the password you set when you exported the wallet
   file in Step 4. One line, nothing else.
3. Save and close it.

Warning: anyone who copies both `FLOP.json` and `password.txt` can
open your wallet. Keep this folder private.

## Step 6 — Check your settings (already created for you)

`config.json` is already in the folder. This is your settings file.
You do **not** need to create or copy anything. Just open it in
Notepad, change something only if you need to, and save.

What each part means:

- `"escrow_flop": 4.4` — how much FLOP you pay for one question.
  This is the only line most people ever change. If your balance is
  low, lower it to an amount you can afford (lowest `0.5`), then save.
  It must still be at or above the miner's current lowest price,
  or the miner will not accept it.
- `"miners": [...]` — the miners the tool tries, one by one, in order.
  If the first miner is busy, it tries the next one. Leave this list
  as it is.
- `"max_fee_checker_flop": 0.01` — your fee safety limit. If the
  network fee is higher than this, the tool stops instead of spending
  your FLOP. Leave it as it is.
- `"keystore": "FLOP.json"` and `"password_file": "password.txt"` —
  the names of your wallet file and password file from Steps 4 and 5.
  Leave them exactly as they are.

If 4.4 FLOP is fine for you, change nothing. Just close the file.

## Step 7 — Run it

Colours tell you what happened: **green** = it worked,
**red** = stop, something is wrong, **yellow** = warning,
**blue** = headings.

If you see red, fix that one thing first. The message tells you what
is missing.

Type this and press Enter:

```
python flop_testnet.py --real
```

The tool will, in order:

1. Check the network fee. If the fee is too high, or the fee cannot
   be read, it stops to protect your FLOP.
2. Try to claim free FLOP from the faucet. If the claim fails, it
   still checks the FLOP you already have.
3. Stop if your balance is too low to pay the miner plus the fee.
4. Ask the miners one by one until one accepts your question.

When it finishes, check your **balance and vouchers** in your wallet
app to confirm it worked. Do not trust the tool's message alone.

If you see `STOP: outcome not confirmed`, it means the tool does not
know if it worked. **Do not run it again** until you have checked
your balance. Never pay twice.

## Common problems

- **Password error** — `password.txt` is still empty, or the password
  inside it is wrong. Open it, check it, and save again.
- **"Your wallet file FLOP.json is not in this folder"** — your wallet file is not in
  this folder, or it has the wrong name. Rename it to exactly
  `FLOP.json`.
- **`python` is not recognised** — Python was not added to PATH.
  Install Python again with "Add python.exe to PATH" ticked, or use
  `py` instead of `python`.
- **`npm` is not recognised** — Node.js is not installed, or the
  terminal was already open before you installed it. Close the
  terminal and open a new one.
- **Fee too high** — the tool stopped on purpose to protect your FLOP.
  Wait a while and try again. Fees go up and down.
- **No live offer / no free capacity** — the miners are busy right
  now, or your amount is below their current lowest price. Wait and
  try again later, or raise your amount if you can afford it. Do not
  keep running it again and again.

## What each file is

- `flop_testnet.py` — the tool itself.
- `config.json` — your settings. Already created for you.
- `password.txt` — empty file. You put your password inside it.
- `fee-check.mjs` — checks the network fee. It cannot spend anything.
- `config.example.json` — a spare copy of the default settings.
- `config.test-low.json` — spare settings for a low balance (1.0 FLOP).
- `SECURITY.md` — the short safety rules.

Your `FLOP.json`, your filled-in `password.txt`, and
`prompt-state.txt` (the list of questions you already used) are
**yours only**. Never upload or share them.
