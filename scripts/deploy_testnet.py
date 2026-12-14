"""Deploy + test EventSwap on GenLayer Studionet (chain 61999).

Fresh throwaway test wallet created in-memory only (key never printed
or stored), funded with test GEN via Studio sim_fundAccount faucet.
No real money. Owner of the deployed contract is that test wallet;
redeploy any time with this script.

Run with a python that has genlayer-py + eth-account installed.
Writes deploy_result.json (addresses/tx hashes only, no keys).
"""

import json
import pathlib
import time

from eth_account import Account
from genlayer_py.chains import studionet
from genlayer_py.client import GenLayerClient

ROOT = pathlib.Path(__file__).resolve().parent.parent
CODE = (ROOT / "contracts" / "event_swap.py").read_text()


def tx_hex(h):
    return h.hex() if hasattr(h, "hex") else str(h)


def wait(client, h, label):
    print(f"waiting {label} {tx_hex(h)}", flush=True)
    receipt = client.wait_for_transaction_receipt(
        h, wait_until="decided", interval=3000, retries=80
    )
    if isinstance(receipt, dict):
        print(label, "exec:", receipt.get("txExecutionResultName"),
              "result:", receipt.get("result_name"),
              "lifecycle:", receipt.get("lifecycle"), flush=True)
    else:
        print(label, "status:", getattr(receipt, "status", None), flush=True)
    return receipt


def main():
    account = Account.create()  # in-memory only
    client = GenLayerClient(studionet, account=account)
    client.initialize_consensus_smart_contract()
    client.provider.make_request(
        method="sim_fundAccount", params=[account.address, 100 * 10**18]
    )
    print("deployer", account.address, "balance", client.get_balance(account.address))

    fees = client.estimate_transaction_fees()
    deploy_tx = client.deploy_contract(code=CODE, account=account, fees=fees)
    receipt = wait(client, deploy_tx, "deploy")
    print("receipt fields:", [a for a in dir(receipt) if not a.startswith("_")])
    contract = receipt.get("recipient") or receipt.get("to_address") if isinstance(receipt, dict) else None
    if isinstance(receipt, dict) and receipt.get("txExecutionResultName") != "FINISHED_WITH_RETURN":
        print("deploy execution failed:", receipt.get("txExecutionResultName"))
        lr = (receipt.get("consensus_data") or {}).get("leader_receipt") or []
        if lr:
            print("leader result:", lr[0].get("result"))
        contract = None
    print("contract candidate:", contract)
    result = {
        "network": "GenLayer Studionet",
        "chain_id": 61999,
        "rpc": "https://studio.genlayer.com/api",
        "deployer_test_wallet": account.address,
        "deploy_tx": tx_hex(deploy_tx),
        "contract_address": str(contract) if contract else None,
        "deploy_status": str(receipt.get("txExecutionResultName","") if isinstance(receipt,dict) else ""),
        "tests": {},
    }
    if not contract:
        # Dump safe receipt repr for diagnosis (no keys in it).
        result["receipt_repr"] = repr(receipt)[:4000]
        (ROOT / "deploy_result.json").write_text(json.dumps(result, indent=2))
        print(json.dumps(result, indent=2))
        return

    def write(fn, args):
        f = client.estimate_transaction_fees_for_write(
            address=contract, function_name=fn, account=account, args=args, kwargs=None
        )
        h = client.write_contract(
            address=contract, function_name=fn, account=account, args=args, fees=f
        )
        r = wait(client, h, fn)
        result["tests"][fn] = {
            "tx": tx_hex(h),
            "status": str(r.get("txExecutionResultName","") if isinstance(r,dict) else ""),
            "result": str(r.get("result_name","") if isinstance(r,dict) else "")[:500],
        }
        return r

    write("add_event", [
        "polymarket_odds",
        "Polymarket odds test event (EventSwap testnet test)",
        "https://polymarket.com",
    ])
    print("events:", client.read_contract(contract, "get_events", account=account))
    write("create_order", ["ETH", 1, 1, "odds_gte_70", "swap_to_usdc", 0])
    print("order1:", client.read_contract(contract, "get_order", args=[1], account=account))
    try:
        write("check_event", [1])
    except Exception as e:
        result["tests"]["check_event"] = {"error": str(e)[:500]}
        print("check_event error:", e)
    print("order1 after check:",
          client.read_contract(contract, "get_order", args=[1], account=account))
    print("executable:",
          client.read_contract(contract, "get_executable_orders", account=account))
    result["tested_at_unix"] = int(time.time())
    (ROOT / "deploy_result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
