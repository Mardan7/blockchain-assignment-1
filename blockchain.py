import time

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

