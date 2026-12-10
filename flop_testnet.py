#!/usr/bin/env python3
"""Flop-Testnet PC test version. Single wallet. Dry-run by default."""
import argparse, hashlib, json, os, random, re, secrets, shutil, subprocess, sys

BASE = os.path.dirname(os.path.abspath(__file__))
COLOR = os.environ.get("NO_COLOR") is None
if os.name == "nt" and COLOR:
    os.system("")  # enable ANSI colours in Windows console
def paint(text, code):
    return f"\033[{code}m{text}\033[0m" if COLOR else text
def ok(text): print(paint("SUCCESS: " + text, "92"))
def err(text): print(paint("ERROR: " + text, "91"))
def warn(text): print(paint("WARNING: " + text, "93"))
def info(text): print(paint(text, "96"))
CONFIG = os.path.join(BASE, "config.json")

def load_config():
    if not os.path.exists(CONFIG):
        example = os.path.join(BASE, "config.example.json")
        if os.path.exists(example):
            shutil.copyfile(example, CONFIG)
            warn("First run: created config.json from config.example.json (default escrow 4.4).")
        else:
            err("Missing config.json and config.example.json.")
            sys.exit(2)
    try:
        with open(CONFIG) as f:
            return json.load(f)
    except Exception as e:
        err(f"config.json is not valid JSON: {e}")
        sys.exit(2)

def cli_cmd(cfg):
    return [shutil.which("npx") or "npx", "--yes", "--package", "@flop-labs/cli@0.11.1", "flop",
            "--network", "testnet", "--rpc", "wss://testnet.flop.network/",
            "--rpc-timeout", "120000", "--keystore", cfg["keystore"],
            "--password-env", "FLOP_PW"]

def run(cmd, env, dry=False, timeout=300):
    print(" ".join(cmd))
    if dry:
        warn("DRY RUN: nothing signed or spent.")
        return 0, ""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=BASE, timeout=timeout)
    except subprocess.TimeoutExpired as e:
        out = ((e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")) + " outcome not confirmed: command timed out"
        print(out.strip())
        return 124, out
    except KeyboardInterrupt:
        err("STOP: you stopped the tool. Outcome not confirmed. Check your balance before running again.")
        return 130, "outcome not confirmed: interrupted"
    except Exception as e:
        err(f"Could not run the command: {e}")
        return 127, str(e)
    out = (p.stdout or "") + (p.stderr or "")
    print(out.strip())
    return p.returncode, out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--real", action="store_true", help="actually claim and spend")
    args = ap.parse_args()
    cfg = load_config()
    try:
        escrow = float(cfg.get("escrow_flop", 3.5))
    except (TypeError, ValueError):
        err("escrow_flop in config.json must be a number like 4.4. Fix it and save. See Step 6.")
        return 2
    if escrow < 0.5:
        err("The amount in config.json is too low. Set escrow_flop to 0.5 or above.")
        return 2
    pw_file = os.path.join(BASE, cfg.get("password_file", "password.txt"))
    if not os.path.exists(pw_file):
        err("password.txt is missing from this folder.")
        return 2
    if not open(pw_file).read().strip():
        err("password.txt is empty. Open it, type your wallet password, and save. See Step 5.")
        return 2
    if not cfg.get("keystore"):
        err("config.json does not name your wallet file. Leave the keystore line as it is.")
        return 2
    miners = cfg.get("miners") or [{"name":"edge-19","miner":cfg.get("miner"),"endpoint":cfg.get("endpoint"),"model":cfg.get("model","qwen/qwen3-8b")}]
    miners = [m for m in miners if isinstance(m, dict) and m.get("miner") and m.get("endpoint") and not m.get("banned")]
    if not miners:
        err("No miner is available in config.json. Leave the miners list as it is.")
        return 2
    if not os.path.exists(os.path.join(BASE, cfg["keystore"])):
        err(f"Your wallet file {cfg['keystore']} is not in this folder. See Step 4.")
        return 2
    env = dict(os.environ)
    env["FLOP_PW"] = open(pw_file).read().strip()
    env["FLOP_INDEXER_URL"] = "https://mailbox.testnet.flop.network"
    dry = not args.real
    info("== Fee check ==")
    try:
        max_fee = float(cfg.get("max_fee_checker_flop", 0.01))
    except (TypeError, ValueError):
        err("max_fee_checker_flop in config.json must be a number like 0.01. See Step 6.")
        return 2
    try:
        fp = subprocess.run([shutil.which("node") or "node", os.path.join(BASE, "fee-check.mjs")], capture_output=True, text=True, timeout=120, cwd=BASE)
        fout = fp.stdout or ""
        if fout.strip():
            print(fout.strip())
        m = re.search(r"partialFee \(FLOP\):\s*([0-9.]+)", fout)
        if m and float(m.group(1)) > max_fee:
            err(f"Fee too high: {m.group(1)} > {max_fee}. Stop.")
            return 3
        if m:
            ok(f"Fee OK: {m.group(1)} FLOP")
        else:
            err("Could not read the network fee, so the tool stopped to protect your FLOP. Check your internet, run npm install (Step 3), then try again.")
            return 3
    except Exception:
        err("Could not check the network fee, so the tool stopped to protect your FLOP. Check your internet, run npm install (Step 3), then try again.")
        return 3
    info("== Faucet claim ==")
    frc, _ = run(cli_cmd(cfg) + ["faucet", "request"], env, dry, timeout=300)
    if not dry and frc != 0:
        warn("Faucet claim did not work. Checking the FLOP you already have.")
    info("== Balance check ==")
    addr = cfg.get("wallet_address")
    if not addr:
        try:
            addr = json.load(open(os.path.join(BASE, cfg["keystore"]))).get("address")
        except Exception:
            addr = None
    if addr and not dry:
        brc, bout = run(cli_cmd(cfg) + ["balance", addr], env, False, timeout=180)
        m = re.search(r"free\s+(\d+)", bout)
        if m:
            bal = int(m.group(1)) / 1e18
            if bal < escrow + 0.05:
                err(f"Your balance is {bal:.4f} FLOP. That is too low for {escrow} FLOP plus the fee. Lower escrow_flop in config.json or claim more FLOP first.")
                return 4
            ok(f"Balance enough: {bal:.4f} FLOP")
        else:
            warn("Could not read your balance. Continuing carefully.")
    elif dry:
        warn("DRY RUN: balance check skipped.")
    else:
        err("Could not find your wallet address in FLOP.json. Export the wallet file again. See Step 4.")
        return 4
    # Unique prompt per user/run: mix topic + angle + example + format.
    topics=["proof-of-work mining","public-key cryptography","how DNS resolves a domain","how TLS handshakes work","database indexing","TCP congestion control","how compilers optimise code","garbage collection","distributed consensus","zero-knowledge proofs","how GPS positioning works","photosynthesis","plate tectonics","supply and demand","inflation and interest rates","how vaccines train immunity","the water cycle","black holes","evolution by natural selection","how vaccines are tested","internet routing","file compression","error-correcting codes","how search engines rank pages","public-key signatures","hash functions","how batteries store energy","solar power systems","how airplanes generate lift","ocean tides"]
    angles=["step by step from first principles","with a worked numerical example","comparing two common approaches","focusing on failure modes and safeguards","through a real-world case study","explaining common misconceptions","from a beginner-friendly angle, then going deeper","with a timeline of how it developed"]
    details=["include clear headings","end with three practical takeaways","include one analogy and explain its limits","include a short checklist","contrast benefits and trade-offs","explain what happens when it breaks"]
    focuses=["pay special attention to cause and effect","define every technical term you use","separate established facts from open questions","show how a beginner could verify the claims","discuss costs, limits, and trade-offs","use a small everyday scenario as the running example","explain the history briefly before the mechanism","finish by answering the most likely follow-up question","compare the ideal design with how it works in practice","highlight the parts people most often misunderstand","walk through one complete example from start to finish","explain why each step is necessary, not just what it does"]
    state_file = os.path.join(BASE, "prompt-state.txt")
    try:
        used = set(json.load(open(state_file)))
    except Exception:
        used = set()
    rng = random.SystemRandom(secrets.randbits(128))
    for _ in range(1000):
        prompt = f"Explain in detail {rng.choice(topics)}, {rng.choice(angles)}. {rng.choice(details).capitalize()}, {rng.choice(focuses)}, and use concrete examples."
        digest = hashlib.sha256(prompt.encode()).hexdigest()
        if digest not in used:
            break
    info(f"Question for the miner: {prompt}")
    info("\n== Asking a miner ==")
    rc = 1
    for m in miners:
        info(f"Trying miner: {m.get('name', m['miner'])}")
        cmd = cli_cmd(cfg) + ["session", "run", "--via", "offer",
            "--miner", m["miner"], "--endpoint", m["endpoint"],
            "--model", m.get("model", cfg.get("model", "qwen/qwen3-8b")),
            "--prompt", prompt, "--max-flop", str(escrow),
            "--max-tokens", "400", "--json"]
        rc, out = run(cmd, env, dry, timeout=900)
        if dry or rc == 0:
            break
        low = out.lower()
        safe_retry = any(x in low for x in ("no live", "no offer", "no free capacity", "not ready", "503"))
        if safe_retry:
            warn(f"{m.get('name','That miner')} is busy. Trying the next miner.")
            continue
        err("STOP: outcome not confirmed. Do not run again until checked.")
        break
    if not dry and rc == 0:
        try:
            used.add(digest)
            with open(state_file, "w") as f:
                json.dump(sorted(used), f)
        except Exception:
            warn("Finished, but the used-question list could not be saved. That is not a money problem.")
    if dry:
        ok("Dry run finished. Nothing was signed, claimed, or spent.")
    elif rc == 0:
        ok("Finished. Check your balance and vouchers in your wallet app to confirm it worked.")
    return rc

if __name__ == "__main__":
    raise SystemExit(main())
