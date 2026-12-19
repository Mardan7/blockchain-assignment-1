import os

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