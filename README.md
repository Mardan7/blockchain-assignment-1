# My Blockchain

A simple educational blockchain project developed in Python. It includes a manual SHA-256 implementation, a Merkle tree, block creation, Proof of Work mining, blockchain verification, and a console client.

## 1. ⚠ Warning

**This project is for learning purposes only.**

- The code is simplified and has not been professionally audited.
- Never use this project with real money or real-world data.
- This project is not intended for production use.

### AI Assistance

ChatGPT was used only as a learning assistant to explain programming concepts, algorithms, and project requirements.

- **Task 1 — SHA-256:** The algorithm and implementation code were written by the student. ChatGPT only explained the SHA-256 algorithm.
- **Tasks 2–5:** The implementation code was written by the student. ChatGPT helped explain the concepts and answer questions.
- **Task 6 — Console Client:** The implementation code was written by the student. ChatGPT helped explain the required functionality.
- **Tests:** The test code was written by the student. ChatGPT helped explain testing concepts and errors.

No AI-generated code was included in the submitted implementation.

## 2. Hash Algorithm

The project uses the **SHA-256 cryptographic hash algorithm**.

SHA-256 was implemented manually from scratch in Python without using external hashing libraries in the implementation.

The implementation was tested with:

- Empty string (`""`).
- `"abc"`.
- A 56-character input.
- An input longer than 64 characters.

The results were compared with Python's `hashlib.sha256` implementation in the test code.

## 3. Project Structure

| File | Description |
|---|---|
| `sha256_hash.py` | Manual SHA-256 implementation and hashing functions. |
| `merkle.py` | Merkle tree functions: `merkle_root`, `merkle_proof`, and `verify_proof`. |
| `blockchain.py` | Block creation, shared JSON storage, mining, and blockchain verification. |
| `main.py` | Console client for interacting with the blockchain. |
| `test_*.py` | Tests for SHA-256, Merkle tree, and blockchain functionality. |
| `PROMPTS.md` | Documentation of AI assistance and learning prompts. |
| `report/` | Project report and screenshots. |
| `chain.json` | Shared blockchain data file created automatically. |

### Generated and Artificial Suffixes

No classes, modules, or functions use the `_generated` or `_artificial` suffixes.

## 4. How to Run

### Requirements

- Python 3.14.

### Start the first miner

```bash
python main.py Miner1
```

### Start the second miner

Open another terminal in the same project directory:

```bash
python main.py Miner2
```

Both clients use the same `chain.json` file to share blockchain data.

### Run Tests

Run each test file separately:

```bash
python test_blockchain.py
```

```bash
python test_shared.py
```

Other test files can be executed using:

```bash
python test_filename.py
```

Replace `test_filename.py` with the actual test filename.

## 5. Who Wrote What

The project was developed by **Mardan Khalilov**.

All project implementation code was written by the student, including the SHA-256 algorithm, Merkle tree, blockchain functionality, mining, verification, console client, and tests.

ChatGPT was used as a learning assistant to explain concepts, clarify requirements, and help understand programming errors.

## 6. Known Limitations

- The blockchain does not implement digital signatures or balance verification.
- The application works locally using a shared JSON file. Network communication is not implemented.
- Two clients should not mine simultaneously because simultaneous file updates may cause data conflicts.
- Proof of Work difficulty is fixed at two leading hexadecimal zeros (`00`).
- A corrupted or invalid `chain.json` file can cause an error when loading the blockchain.
- The SHA-256 and Merkle tree implementations are educational and are not optimized for production use.