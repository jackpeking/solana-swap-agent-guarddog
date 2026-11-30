"""Minimal pre-trade safety gate for Web3 AI trading agents using GuardDog REST API."""

import os
import sys
import httpx

GUARDDOG_API = "https://api.guarddog.top/v1/check"


def check_token_before_swap(chain: str, target: str, action: str = "swap") -> dict:
    """
    Query GuardDog before executing a swap or approval.
    REST contract: GET /v1/check?chain={chain}&target={address}&action={swap|approve}
    Supported chains on REST: eth, bsc, sol, base.
    Returns verdict: PASS | WARN | BITE
    """
    headers = {}
    token = os.getenv("ATG_TOKEN")
    if token:
        headers["X-ATG-Token"] = token

    params = {"chain": chain, "target": target, "action": action}
    with httpx.Client(timeout=5.0) as client:
        resp = client.get(GUARDDOG_API, params=params, headers=headers)
        resp.raise_for_status()
        return resp.json()


def safe_execute_swap(chain: str, token_address: str, amount_usd: float) -> None:
    result = check_token_before_swap(chain=chain, target=token_address, action="swap")
    verdict = str(result.get("verdict", "")).upper()
    risk_score = result.get("risk_score")
    reasons = result.get("reasons", [])

    if verdict == "BITE":
        print(f"[BLOCKED] {chain}:{token_address} | score={risk_score} | reasons={reasons}")
        return

    if verdict == "WARN":
        adjusted = round(amount_usd * 0.25, 2)
        print(f"[WARN] Sizing down from ${amount_usd} to ${adjusted} | reasons={reasons}")
        # Replace with your DEX router / Jupiter / 0x swap call
        return

    if verdict == "PASS":
        print(f"[PASS] Safe to swap ${amount_usd} on {chain}:{token_address} | score={risk_score}")
        # Replace with your DEX router / Jupiter / 0x swap call
        return

    print(f"[UNKNOWN VERDICT] Aborting safely: {result}")


if __name__ == "__main__":
    # Example: Wrapped SOL on Solana
    sample_chain = sys.argv[1] if len(sys.argv) > 1 else "sol"
    sample_addr = (
        sys.argv[2]
        if len(sys.argv) > 2
        else "So11111111111111111111111111111111111111112"
    )
    safe_execute_swap(chain=sample_chain, token_address=sample_addr, amount_usd=100.0)
