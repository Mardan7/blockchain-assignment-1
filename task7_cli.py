"""Console wallet and explorer. # va_"""
import json
import time
from pathlib import Path
from task1_rsa import generate_keypair
from task2_signature import sign_synthetic
from task3_wallet import balance, create_account, get_account
from task4_transactions import canonical_payload, make_transaction
from task5_pos import create_block, create_pos_chain, select_validator
from task6_verify import verify_chain
from sha256_hash import sha256

CHAIN_FILE = Path("assignment2_chain.json")


def _load():
    if CHAIN_FILE.exists():
        return json.loads(CHAIN_FILE.read_text(encoding="utf-8"))
    account = create_account("genesis")
    chain = create_pos_chain(get_account("genesis"))
    CHAIN_FILE.write_text(json.dumps(chain, indent=2), encoding="utf-8")
    return chain


def va_screen(title, body):
    print("=== " + title + " ===")
    print(body)
    print("View: accounts | balances | blocks | transactions")


def va_show_blocks(chain):
    va_screen("Blocks", "\n".join(f"{b['number']}: {b['hash']} validator={b['validator']}" for b in chain["blocks"]))


def va_show_block(chain, number):
    block = chain["blocks"][number]
    va_screen("Block", json.dumps(block, indent=2))


def va_find_transaction(chain, txid):
    for block in chain["blocks"]:
        for tx in block["transactions"]:
            if tx["id"] == txid:
                va_screen("Transaction", "confirmed in block " + str(block["number"]) + "\n" + json.dumps(tx))
                return
    for tx in chain.get("pending", []):
        if tx["id"] == txid:
            va_screen("Transaction", "waiting for confirmation\n" + json.dumps(tx))
            return
    va_screen("Transaction", "not found")


def _account_choice():
    name = input("Account name: ").strip()
    return name, get_account(name)


def _spendable(chain, address, locked=False):
    return [(key, value) for key, value in chain["utxo"].items()
            if value["owner"] == address and value.get("locked", False) == locked]


def main():
    chain = _load()
    while True:
        va_screen("Assignment 2 PoS", "1 create account/faucet\n2 balances\n3 send\n4 stake\n5 unstake\n6 create block\n7 view block\n8 find transaction\n9 verify\n0 exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            if choice == "1":
                name = input("New account: ").strip()
                account = create_account(name)
                faucet_tx = make_transaction("faucet", [],
                    [{"owner": account["address"], "amount": 100, "locked": False}],
                    "faucet grant", int(time.time()), get_account(name), "faucet:" + account["address"])
                chain.setdefault("pending", []).append(faucet_tx)
                print("Created", account["address"], "; faucet 100 coins is waiting for a block.")
            elif choice == "2":
                name, account = _account_choice()
                va_screen("Balance", str(balance(account["address"], chain["utxo"])))
            elif choice in ("3", "4", "5"):
                name, account = _account_choice()
                locked = choice == "5"
                choices = _spendable(chain, account["address"], locked)
                if not choices:
                    raise ValueError("no matching UTXO")
                source, coin = choices[0]
                amount = int(input("Amount: "))
                if amount <= 0 or amount > coin["amount"]:
                    raise ValueError("amount exceeds selected UTXO")
                target = account["address"] if choice != "3" else get_account(input("Recipient account: ").strip())["address"]
                kind = {"3": "send", "4": "stake", "5": "unstake"}[choice]
                output_locked = choice == "4" or (choice == "5" and coin["amount"] > amount)
                outputs = [{"owner": target, "amount": amount, "locked": output_locked}]
                if coin["amount"] > amount:
                    outputs.append({"owner": account["address"], "amount": coin["amount"] - amount, "locked": coin.get("locked", False)})
                tx = make_transaction(kind, [source], outputs, "CLI " + kind, int(time.time()), account,
                                      sha256(str(time.time_ns())))
                chain.setdefault("pending", []).append(tx)
                print("Waiting transaction", tx["id"])
            elif choice == "6":
                prev = chain["blocks"][-1]
                stakes = {}
                for out in chain["utxo"].values():
                    if out.get("locked"):
                        stakes[out["owner"]] = stakes.get(out["owner"], 0) + out["amount"]
                address = select_validator(prev["hash"], prev["number"] + 1, stakes)
                name = input("Selected validator account name: ").strip()
                account = get_account(name)
                if account["address"] != address:
                    raise ValueError("selected validator is " + address)
                create_block(chain, list(chain.get("pending", [])), account)
                print("Block created")
            elif choice == "7":
                va_show_blocks(chain)
                va_show_block(chain, int(input("Block number: ")))
            elif choice == "8":
                va_find_transaction(chain, input("Transaction id: ").strip())
            elif choice == "9":
                va_screen("Verification", verify_chain(chain))
            else:
                print("Unknown choice")
        except (ValueError, KeyError) as error:
            print("Error:", error)
        CHAIN_FILE.write_text(json.dumps(chain, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()


# Task 7 view functions by assistant Codex.
