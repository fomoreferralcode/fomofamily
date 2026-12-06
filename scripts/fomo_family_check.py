#!/usr/bin/env python3
"""Fomo Family checker for referral code CODE10.

Computes no-code vs CODE10 spot fees per Help Center #14436214 (fee bands)
and #15171268 (10% discount, 0.50% -> 0.45%, code until first trade,
referrer earns 25% of referred fees). Also runs the $200 three-outcome
fee-line check, validates the Fomo Family facts file, and audits the
small family-phrase registry CSV.

Usage:
    python3 scripts/fomo_family_check.py 250
    python3 scripts/fomo_family_check.py 250 --chain base --json
    python3 scripts/fomo_family_check.py --check-200
    python3 scripts/fomo_family_check.py --check-facts data/fomo-family-facts-2026.json
    python3 scripts/fomo_family_check.py --audit-registry data/fomo-family-referral-codes-2026.csv
"""
import argparse
import csv
import json
import re
import sys

SOLANA_STD_PCT = 0.0050
REF_DISCOUNT = 0.10
EVM_CHAINS = {"base", "bnb", "monad", "ethereum", "robinhood", "arc", "elysium"}
BASE_URL = "https://fomoreferralcode.github.io/fomofamily/"


def quote_spot_fee(order_usd: float, chain: str = "solana", has_code: bool = True) -> dict:
    """Compute standard vs CODE10 spot fees per HC #14436214 and #15171268."""
    if order_usd <= 0:
        raise ValueError("Order size in USD/USDC must be positive.")
    c = chain.lower().strip()
    if c == "solana":
        if order_usd < 5.0:
            std = 0.10
            disc = 0.10
            band = "under 5 USDC fixed floor (unchanged by referral code)"
        elif order_usd < 47.50:
            std = order_usd * 0.02
            disc = std
            band = "5 to 47.49 USDC 2.00% band (unchanged by referral code)"
        elif order_usd < 190.0:
            std = 0.95
            disc = 0.95
            band = "47.50 to 189.99 USDC fixed 0.95 floor (unchanged by referral code)"
        else:
            std = order_usd * SOLANA_STD_PCT
            disc = std * (1.0 - REF_DISCOUNT)
            band = "190 USDC and above percentage tier (0.50% -> 0.45% with CODE10)"
        gas_note = "Solana gas, priority fees, and token rent covered by Fomo"
    elif c in EVM_CHAINS or c == "evm":
        std = order_usd * SOLANA_STD_PCT
        disc = std * (1.0 - REF_DISCOUNT)
        band = "EVM percentage spot tier (0.50% -> 0.45% with CODE10)"
        gas_note = "User-paid network gas shown on the execution quote"
    else:
        raise ValueError(
            "Unsupported network '%s'. Choose solana, evm, or %s."
            % (chain, ", ".join(sorted(EVM_CHAINS)))
        )

    fee_paid = disc if has_code else std
    return {
        "chain": c,
        "order_usd": round(order_usd, 2),
        "band": band,
        "standard_fee_usd": round(std, 4),
        "discounted_fee_usd": round(disc, 4),
        "applied_fee_usd": round(fee_paid, 4),
        "saved_usd": round(std - disc, 4),
        "referrer_25pct_usd": round(fee_paid * 0.25, 4),
        "gas_policy": gas_note,
    }


def check_200() -> dict:
    """The $200 fee-line check: three honest outcomes on a Solana trade."""
    return {
        "order_usd": 200,
        "chain": "solana",
        "no_code_usd": 1.00,
        "code10_percentage_rate_usd": 0.90,
        "code10_fixed_floor_usd": 0.95,
        "zone_note": (
            "190 to 211 USDC is unanswered by the Help Center: "
            "0.95 / 0.0045 = 211.11, so the floor and the percentage rate "
            "cross at about $211. Either $0.90 or $0.95 proves the code "
            "is active; $1.00 proves it is not."
        ),
        "unambiguous_check": {"order_usd": 250, "no_code_usd": 1.25, "code10_usd": 1.13},
    }


def check_facts(path: str) -> dict:
    """Validate the facts file: every fact has a source and a check date."""
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    facts = data.get("facts", [])
    problems = []
    for fact in facts:
        key = fact.get("key", "?")
        if not (fact.get("source") or "").strip():
            problems.append("fact %s has no source" % key)
        if not (fact.get("checked") or "").strip():
            problems.append("fact %s has no check date" % key)
    if not (data.get("checked") or "").strip():
        problems.append("file has no top-level check date")
    return {
        "file": path,
        "total_facts": len(facts),
        "problems": problems,
        "status": "OK" if not problems else "CHECK FAILED",
    }


def audit_registry(path: str) -> dict:
    """Audit the small family registry: CODE10 present, no live claim above 10%.

    Claims above 10% are only acceptable when the verdict calls them false.
    Any referral-earnings (Rewards) figure is a failure.
    """
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    codes = [r["code"] for r in rows]
    problems = []
    if "CODE10" not in codes:
        problems.append("CODE10 missing from registry")
    if len(codes) != len(set(codes)):
        problems.append("duplicate codes in registry")
    for r in rows:
        claim = r.get("claim_en", "") or ""
        verdict = r.get("verdict_en", "") or ""
        for m in re.finditer(r"(\d+(?:\.\d+)?)%", claim):
            if float(m.group(1)) > 10.0 and not verdict.startswith("False"):
                problems.append(
                    "code %s claims %s but verdict does not call it false"
                    % (r["code"], m.group(0))
                )
        if re.search(r"\$\d", claim + verdict):
            problems.append("code %s carries a dollar figure" % r["code"])
    return {
        "file": path,
        "total_codes": len(rows),
        "code10_present": "CODE10" in codes,
        "problems": problems,
        "status": "OK" if not problems else "CHECK FAILED",
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Fomo Family Checker (referral code CODE10)"
    )
    parser.add_argument("order_usd", type=float, nargs="?", default=250.0,
                        help="Single swap order size in USDC/USD")
    parser.add_argument("--chain", default="solana",
                        help="Target chain: solana, base, bnb, monad, ethereum, robinhood, arc, elysium")
    parser.add_argument("--no-code", action="store_true",
                        help="Quote without a referral code")
    parser.add_argument("--check-200", action="store_true",
                        help="Print the $200 three-outcome fee-line check")
    parser.add_argument("--check-facts", metavar="JSON",
                        help="Validate the Fomo Family facts JSON file")
    parser.add_argument("--audit-registry", metavar="CSV",
                        help="Audit the small family registry CSV")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    if args.check_200:
        out = check_200()
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Fomo $200 Fee-Line Check | Solana lowest-fee route")
        print("No code: $%.2f" % out["no_code_usd"])
        print("CODE10 + percentage rate: $%.2f" % out["code10_percentage_rate_usd"])
        print("CODE10 + fixed floor: $%.2f" % out["code10_fixed_floor_usd"])
        print(out["zone_note"])
        u = out["unambiguous_check"]
        print("Unambiguous check: $%d trade -> $%.2f no code, $%.2f with CODE10"
              % (u["order_usd"], u["no_code_usd"], u["code10_usd"]))
        return

    if args.check_facts:
        out = check_facts(args.check_facts)
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Facts check: %s" % out["file"])
        print("Total facts: %d" % out["total_facts"])
        print("Status: %s" % out["status"])
        if out["problems"]:
            for p in out["problems"]:
                print("Problem: %s" % p)
            sys.exit(1)
        return

    if args.audit_registry:
        out = audit_registry(args.audit_registry)
        if args.json:
            print(json.dumps(out, indent=2))
            return
        print("Registry audit: %s" % out["file"])
        print("Total codes: %d" % out["total_codes"])
        print("CODE10 present: %s" % out["code10_present"])
        print("Status: %s" % out["status"])
        if out["problems"]:
            for p in out["problems"]:
                print("Problem: %s" % p)
            sys.exit(1)
        return

    q = quote_spot_fee(args.order_usd, args.chain, not args.no_code)
    if args.json:
        print(json.dumps(q, indent=2))
        return
    label = "With CODE10" if not args.no_code else "No code"
    print("Fomo Spot Quote | Chain=%s | Order=$%.2f | %s" % (q["chain"], q["order_usd"], q["band"]))
    print("Standard Fee: $%.4f -> %s: $%.4f (saved $%.4f)"
          % (q["standard_fee_usd"], label, q["applied_fee_usd"], q["saved_usd"]))
    print("Referrer earns 25%% of the paid fee: $%.4f" % q["referrer_25pct_usd"])
    print("Gas Policy: %s" % q["gas_policy"])
    if not args.no_code and q["chain"] == "solana" and 190.0 <= q["order_usd"] <= 211.0:
        print("Note: 190 to 211 USDC is unanswered by the Help Center: "
              "0.95 / 0.0045 = 211.11, so the floor and the percentage rate "
              "cross at about $211. The fee above uses the percentage rate; "
              "the $0.95 floor is the other possible outcome.")


if __name__ == "__main__":
    main()
