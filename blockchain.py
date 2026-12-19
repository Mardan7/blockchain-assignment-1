import time
import json
import os

from sha256_hash import sha256
from merkle import merkle_root


def header_string(block):
    return (
        str(block["number"]) + "|" +
        str(block["time"]) + "|" +
        block["previous_hash"] + "|" +
        block["merkle_root"] + "|" +
        block["miner"] + "|" +
        str(block["nonce"])
    )


def block_hash(block):
    return sha256(header_string(block))


def create_genesis(message):
    records = [message]

    block = {
        "number": 0,
        "time": int(time.time()),
        "previous_hash": "0" * 64,
        "merkle_root": merkle_root(records),
        "miner": "genesis",
        "nonce": 0,
        "records": records
    }

    block["hash"] = block_hash(block)

    return block

def save_chain(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_chain(path):
    if not os.path.exists(path):
        data = {
            "blocks": [create_genesis("Genesis block")],
            "pending": []
        }

        save_chain(path, data)
        return data

    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data


def add_record(path, text):
    data = load_chain(path)

    data["pending"].append(text)

    save_chain(path, data)


def get_pending(path):
    data = load_chain(path)

    return data["pending"]