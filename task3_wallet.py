"""Local educational accounts and UTXO-based wallet balances. # Codex_artificial"""
import json
from pathlib import Path
from sha256_hash import sha256
from task1_rsa import generate_keypair

WALLET_FILE = Path("wallets.json")


def _read(path=WALLET_FILE):
    if not Path(path).exists():
        return {}
    return json.loads(Path(path).read_text(encoding="utf-8"))


def create_account(name, path=WALLET_FILE):
    accounts = _read(path)
    if not name or name in accounts:
        raise ValueError("account name must be unique and non-empty")
    public, private = generate_keypair()
    address = sha256(f"{public[0]}:{public[1]}")
    accounts[name] = {"address": address, "public_key": list(public), "private_key": list(private)}
    Path(path).write_text(json.dumps(accounts, indent=2), encoding="utf-8")
    return {"name": name, "address": address, "public_key": list(public)}


def get_account(name, path=WALLET_FILE):
    try:
        return _read(path)[name]
    except KeyError as error:
        raise ValueError("unknown account") from error


def faucet(name, utxo, path=WALLET_FILE):
    """Create a faucet UTXO once; returns the deterministic output id."""
    account = get_account(name, path)
    output_id = "faucet:" + account["address"]
    if output_id not in utxo:
        utxo[output_id] = {"owner": account["address"], "amount": 100, "locked": False}
    return output_id


def balance(address, utxo):
    available = sum(item["amount"] for item in utxo.values()
                    if item["owner"] == address and not item.get("locked", False))
    locked = sum(item["amount"] for item in utxo.values()
                 if item["owner"] == address and item.get("locked", False))
    return {"available": available, "locked": locked, "total": available + locked}


# Wallet implementation by Codex_artificial.
