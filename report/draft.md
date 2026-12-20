# Project Report Draft

## Task 1 – SHA-256

**Feature:** I made my own SHA-256 hash function.

**Snippet:**
File: `sha256_hash.py`  
Lines: 34–45

```python
def pad_message(data):
    bit_length = len(data) * 8

    padded = data + b"\x80"

    while len(padded) % 64 != 56:
        padded = padded + b"\x00"

    length_bytes = []
    shift = 56

    while shift >= 0:
```

**Written by:** Mardan Khalilov.

**Use of tools:** Python, VS Code, ChatGPT for explanations.

**Explanation:**  
First, I prepare the message before hashing. I add one byte and then zeros to the message. The message must have the correct length for SHA-256. After that, I add the original message length. This is called padding.

## Task 2 – Merkle Tree

**Feature:** I made Merkle Root, Merkle Proof and Proof Verification.

**Snippet:**  
File: `merkle.py`  
Lines: 33–44

```python
def merkle_proof(records, index):
    if len(records) == 0:
        raise ValueError("Records list cannot be empty")

    if index < 0 or index >= len(records):
        raise IndexError("Invalid record index")

    level = [sha256(r) for r in records]
    pos = index
    proof = []

    while len(level) > 1:
```

**Written by:** Mardan Khalilov, with ChatGPT assistance.

**Use of tools:** Python, VS Code, ChatGPT for explanations and help with code.

**Explanation:**  
First, the program makes a hash for every record. Then it builds the Merkle Tree level by level. For a proof, it saves the hash of the neighbour record. This proof can be used to check one record without checking the whole tree.

## Task 3 – Blockchain

**Feature:** I made blocks and connected them using hashes.

**Snippet:**  
File: `blockchain.py`  
Lines: 9–16

```python
def header_string(block):
    return (
        str(block["number"]) + "|" +
        str(block["time"]) + "|" +
        block["previous_hash"] + "|" +
        block["merkle_root"] + "|" +
        block["miner"] + "|" +
        str(block["nonce"])
    )
```

**Written by:** Mardan Khalilov, with ChatGPT assistance.

**Use of tools:** Python, JSON, VS Code, ChatGPT for explanations and help with code.

**Explanation:**  
Every block has its own information. The header contains the block number, time, previous hash, Merkle Root, miner and nonce. The program uses this information to calculate the block hash. Each new block is connected to the previous block using its hash.

## Task 4 – Mining

**Feature:** I added Mining and Proof of Work.

**Snippet:**  
File: `blockchain.py`  
Lines: 75–88

```python
def mine_block(path, miner):
    # Step 1: Load latest chain
    data = load_chain(path)

    # Step 2: Create records
    records = ["reward -> " + miner + ": 50"]
    records.extend(data["pending"])

    # Step 3: Calculate Merkle root
    root = merkle_root(records)

    # Step 4: Create block header
    previous_block = data["blocks"][-1]
```

**Written by:** Mardan Khalilov, with ChatGPT assistance.

**Use of tools:** Python, VS Code, ChatGPT for explanations and help with code.

**Explanation:**  
First, the program loads the blockchain and waiting records. Then it adds a reward for the miner. After that, it calculates the Merkle Root and prepares a new block. The program searches for a nonce that gives a hash starting with two zeros. When it finds the correct hash, the block is added to the chain.

## Task 5 – Blockchain Verification

**Feature:** I made a function to check if the blockchain is valid.

**Snippet:**  
File: `blockchain.py`  
Lines: 126–141

```python
def verify_chain(path):
    # Load the latest blockchain
    data = load_chain(path)
    blocks = data["blocks"]

    for i in range(len(blocks)):
        block = blocks[i]

        # Step 1: Check block number
        if block["number"] != i:
            return "Block " + str(i) + ": wrong block number"

        # Check previous hash
        if i > 0:
            previous_block = blocks[i - 1]
```

**Written by:** Mardan Khalilov, with ChatGPT assistance.

**Use of tools:** Python, JSON, VS Code, ChatGPT for explanations and help with code.

**Explanation:**  
This function checks every block in the blockchain. It checks the block number and the hash of the previous block. It also checks the Merkle Root, block hash and Proof of Work. If something is wrong, the program shows an error with the block number. If everything is correct, it says that the blockchain is valid.

## Task 6 – Console Client and Tests

**Feature:** I made a console application to work with the blockchain.

**Snippet:**  
File: `main.py`  
Lines: 28–41

```python
while True:

    # Always load fresh blockchain data
    data = load_chain(CHAIN_FILE)
    blocks = data["blocks"]

    # Header
    print("\n=== My Blockchain ===")
    print("Miner:", miner)
    print("author:", AUTHOR)
    print("file:", CHAIN_FILE)
    print("interface: handmade")
    print("blocks:", len(blocks))
```

**Written by:** Mardan Khalilov, with ChatGPT assistance.

**Use of tools:** Python, VS Code, GitHub, ChatGPT for explanations, code assistance and debugging.

**Explanation:**  
The program has a simple menu in the console. The user can add records, see waiting records and mine new blocks. The program can also verify the blockchain and check Merkle Proofs. I also made tests to check different parts of the project. These tests help find errors and check if the functions work correctly.