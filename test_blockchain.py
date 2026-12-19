import os
import json

from blockchain import verify_chain
from blockchain import block_hash, create_genesis, header_string, load_chain, add_record, get_pending


TEST_FILE = "test_chain.json"


if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)


data = load_chain(TEST_FILE)

assert len(data["blocks"]) == 1
assert data["blocks"][0]["number"] == 0
assert data["pending"] == []

print("Test 1 passed: New chain created")

add_record(TEST_FILE, "Alice -> Bob: 30")

pending = get_pending(TEST_FILE)

assert "Alice -> Bob: 30" in pending

print("Test 2 passed: Record added")


data = load_chain(TEST_FILE)

assert "Alice -> Bob: 30" in data["pending"]

print("Test 3 passed: Record saved in file")


add_record(TEST_FILE, "Bob -> Charlie: 10")

pending = get_pending(TEST_FILE)

assert len(pending) == 2

print("Test 4 passed: Multiple records")



os.remove(TEST_FILE)

print("\nAll shared file tests passed!")

genesis = create_genesis("Genesis block")

assert genesis["number"] == 0
assert genesis["previous_hash"] == "0" * 64
assert genesis["miner"] == "genesis"
assert genesis["nonce"] == 0
assert genesis["records"] == ["Genesis block"]
assert len(genesis["hash"]) == 64

print("Test 1 passed: Genesis block")


header = header_string(genesis)

assert header == (
    str(genesis["number"]) + "|" +
    str(genesis["time"]) + "|" +
    genesis["previous_hash"] + "|" +
    genesis["merkle_root"] + "|" +
    genesis["miner"] + "|" +
    str(genesis["nonce"])
)

print("Test 2 passed: Header string")



assert genesis["hash"] == block_hash(genesis)

print("Test 3 passed: Block hash")


original_hash = genesis["hash"]

genesis["miner"] = "Mardan"
changed_hash = block_hash(genesis)

assert original_hash != changed_hash

print("Test 4 passed: Hash changes after modification")


print("\nAll blockchain tests passed!")



import os

from blockchain import (
    load_chain,
    add_record,
    mine_block
)


TEST_FILE = "test_mining.json"

if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)



load_chain(TEST_FILE)

add_record(TEST_FILE, "Alice -> Bob: 30")
add_record(TEST_FILE, "Bob -> Charlie: 20")
add_record(TEST_FILE, "Charlie -> David: 10")


block1 = mine_block(TEST_FILE, "Miner1")

assert block1["number"] == 1
assert block1["hash"].startswith("00")
assert len(block1["records"]) == 4
assert block1["previous_hash"] == load_chain(TEST_FILE)["blocks"][0]["hash"]

print("Test 1 passed: First block mined")



data = load_chain(TEST_FILE)

assert data["pending"] == []

print("Test 2 passed: Pending cleared")



block2 = mine_block(TEST_FILE, "Miner2")

assert block2["number"] == 2
assert block2["hash"].startswith("00")
assert block2["previous_hash"] == block1["hash"]

print("Test 3 passed: Second block linked")


assert len(block2["records"]) == 1
assert block2["records"][0] == "reward -> Miner2: 50"

print("Test 4 passed: Reward only")


# Cleanup
os.remove(TEST_FILE)

print("\nAll mining tests passed!")

# Test 1: Valid blockchain
TEST_FILE = "test_verify.json"

if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)

load_chain(TEST_FILE)

add_record(TEST_FILE, "Alice -> Bob: 30")
block1 = mine_block(TEST_FILE, "Miner1")

add_record(TEST_FILE, "Bob -> Charlie: 20")
block2 = mine_block(TEST_FILE, "Miner2")

assert verify_chain(TEST_FILE) == "Blockchain is valid"

print("Test 1 passed: Valid blockchain")


# Test 2: Wrong Merkle root
with open(TEST_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

data["blocks"][1]["records"][1] = "Changed record"

with open(TEST_FILE, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

assert verify_chain(TEST_FILE) == "Block 1: wrong Merkle root"

print("Test 2 passed: Wrong Merkle root")


# Test 3: Wrong block hash
with open(TEST_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

data["blocks"][1]["records"][1] = "Alice -> Bob: 30"
data["blocks"][2]["miner"] = "ChangedMiner"

with open(TEST_FILE, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

assert verify_chain(TEST_FILE) == "Block 2: wrong block hash"

print("Test 3 passed: Wrong block hash")


# Test 4: Wrong previous hash
with open(TEST_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

data["blocks"][2]["miner"] = "Miner2"
data["blocks"][2]["previous_hash"] = "123456789"

with open(TEST_FILE, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

assert verify_chain(TEST_FILE) == "Block 2: wrong previous hash"

print("Test 4 passed: Wrong previous hash")


# Test 5: Wrong Proof of Work hash
with open(TEST_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

data["blocks"][2]["previous_hash"] = data["blocks"][1]["hash"]
data["blocks"][1]["hash"] = "123456789"

with open(TEST_FILE, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

assert verify_chain(TEST_FILE) == "Block 1: wrong block hash"

print("Test 5 passed: Wrong block hash detected")

# Test 6: Wrong Proof of Work

with open(TEST_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)

block = data["blocks"][1]

# Find a nonce that produces a valid hash without "00"
while True:
    block["nonce"] += 1
    new_hash = block_hash(block)

    if not new_hash.startswith("00"):
        break

# Save the correctly calculated hash
block["hash"] = new_hash

with open(TEST_FILE, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

assert verify_chain(TEST_FILE) == "Block 1: hash does not start with 00"

print("Test 6 passed: Wrong Proof of Work detected")

# Cleanup
os.remove(TEST_FILE)

print("\nAll verification tests passed!")