"""Proof of stake block creation and deterministic validator selection. # Victor_bot"""
import json
import time
from merkle import merkle_root
from sha256_hash import sha256
from task2_signature import sign_synthetic
from task4_transactions import apply_transaction, canonical_payload, validate_transaction


def select_validator(previous_hash, block_number, stakes):
    ordered = sorted((address, amount) for address, amount in stakes.items() if amount > 0)
    total = sum(amount for _, amount in ordered)
    if not total:
        raise ValueError("no positive stake")
    point = int(sha256(f"{previous_hash}:{block_number}"), 16) % total
    for address, amount in ordered:
        if point < amount:
            return address
        point -= amount
    raise AssertionError("unreachable")


def _block_payload(block):
    return json.dumps({key: block[key] for key in
                       ("number", "previous_hash", "validator", "timestamp", "transactions", "reward", "public_key")},
                      sort_keys=True, separators=(",", ":"))


def create_genesis(account):
    address = account["address"]
    tx = {"id": "genesis", "type": "genesis", "inputs": [],
          "outputs": [{"owner": address, "amount": 50, "locked": True}],
          "note": "initial locked stake", "timestamp": 0}
    root = merkle_root([canonical_payload(tx)])
    return {"number": 0, "previous_hash": "0" * 64, "validator": address,
            "timestamp": 0, "transactions": [tx], "reward": 0, "public_key": account["public_key"], "merkle_root": root,
            "signature": "genesis", "hash": sha256(_block_payload({"number": 0,
            "previous_hash": "0" * 64, "validator": address, "timestamp": 0,
            "transactions": [tx], "reward": 0, "public_key": account["public_key"]}))}


def create_block(chain, transactions, validator_account):
    previous = chain["blocks"][-1]
    utxo = dict(chain["utxo"])
    pending = list(chain.get("pending", []))
    for tx in transactions:
        valid, reason = validate_transaction(tx, utxo, pending)
        if not valid:
            raise ValueError(reason)
        apply_transaction(tx, utxo)
    stakes = {}
    for item in utxo.values():
        if item.get("locked"):
            stakes[item["owner"]] = stakes.get(item["owner"], 0) + item["amount"]
    address = select_validator(previous["hash"], previous["number"] + 1, stakes)
    if address != validator_account["address"]:
        raise ValueError("account is not selected validator")
    block = {"number": previous["number"] + 1, "previous_hash": previous["hash"],
             "validator": address, "timestamp": int(time.time()),
             "transactions": transactions, "reward": 10, "public_key": validator_account["public_key"]}
    block["merkle_root"] = merkle_root([canonical_payload(tx) for tx in transactions] + ["reward:" + address + ":10"])
    payload = _block_payload(block)
    block["signature"] = sign_synthetic(payload, tuple(validator_account["private_key"]))
    block["hash"] = sha256(payload + ":" + str(block["signature"]))
    utxo[f"reward:{block['number']}"] = {"owner": address, "amount": 10, "locked": False}
    chain["blocks"].append(block)
    chain["utxo"] = utxo
    chain["pending"] = []
    return block


# Task 5 validator bot by Codex: Victor_bot.


def create_pos_chain(account):
    genesis = create_genesis(account)
    return {"blocks": [genesis], "pending": [], "utxo": {
        "genesis:0": {"owner": account["address"], "amount": 50, "locked": True}}}


def stake_experiment(account, block_count=100):
    if block_count < 100:
        raise ValueError("experiment must contain at least 100 blocks")
    chain = create_pos_chain(account)
    for _ in range(block_count):
        create_block(chain, [], account)
    return {"blocks": len(chain["blocks"]) - 1, "final_supply":
            sum(item["amount"] for item in chain["utxo"].values()),
            "validator": chain["blocks"][-1]["validator"]}
