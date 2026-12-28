# Blockchain Assignment 2

## Learning-project warning

This repository is an educational project. Do not use it to store real funds or private keys.

## AI-written modules

Assignment 2 modules and tests authored by Codex: `task1_rsa.py`, `task2_signature.py`, `task3_wallet.py`, `task4_transactions.py`, `task5_pos.py`, `task6_verify.py`, `task7_cli.py`, and `test_assignment2.py`.

Chosen asymmetric algorithm: RSA.

Assignment 2 adds an educational RSA wallet and proof of stake chain in separate task modules. Assignment 1 hash and Merkle implementations are imported directly and remain unchanged.

## Run

Requires Python 3.13 or newer.

```powershell
python task7_cli.py
```

Use the console menu to create accounts, send coins, stake, unstake, create blocks, inspect blocks, find a transaction, and verify the chain. A new account receives a signed 100 coin faucet transaction; the coins become spendable after a validator includes it in a block. Validator accounts need locked stake to be selected. The first run creates a local genesis wallet and chain.

The local files `wallets.json` and `assignment2_chain.json` are ignored by Git. Wallets contain RSA private keys and are for this educational project only.

## Task modules

- `task1_rsa.py`: modular arithmetic, Miller Rabin, RSA key generation, encryption and decryption.
- `task2_signature.py`: SHA-256-based RSA signature demo.
- `task3_wallet.py`: local accounts, faucet helper, and available/locked UTXO balances.
- `task4_transactions.py`: canonical transaction payloads and UTXO validation.
- `task5_pos.py`: deterministic stake-weighted validators, block signatures, rewards, genesis, and 100 block experiment.
- `task6_verify.py`: chain replay, supply checks, and four tampering examples.
- `task7_cli.py`: console wallet and explorer.

## Tests and experiment

```powershell
python -m unittest test_assignment2 -v
```

The stake experiment can be run from Python with `stake_experiment(account, 100)` after creating an account using `task3_wallet.create_account`. It reports the number of produced blocks and the final UTXO supply.

## Limitations

This is a learning implementation. It uses textbook RSA signatures without padding, stores private keys as local JSON, and has no network or production-grade persistence. Do not use it for real funds.

<!-- [AI] -->
