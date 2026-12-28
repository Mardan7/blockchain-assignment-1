"""Unit tests for Assignment 2 core flows."""
import tempfile
import unittest
from pathlib import Path

from task1_rsa import extended_gcd, generate_keypair, is_probable_prime, mod_exp, modular_inverse
from task2_signature import sign_synthetic, verify_synthetic
from task3_wallet import balance, create_account, get_account
from task4_transactions import make_transaction, validate_transaction
from task5_pos import create_block, create_pos_chain, stake_experiment
from task6_verify import attack_copies, verify_chain


class AssignmentTwoTests_generated(unittest.TestCase):
    def account(self, path, name):
        created = create_account(name, path)
        return created, get_account(name, path)

    def test_rsa_math_and_signature(self):
        self.assertEqual(mod_exp(7, 128, 13), 3)
        self.assertEqual(extended_gcd(35, 15)[0], 5)
        self.assertEqual(modular_inverse(3, 11), 4)
        self.assertTrue(is_probable_prime(101))
        self.assertFalse(is_probable_prime(91))
        public, private = generate_keypair(512)
        signature = sign_synthetic("message", private)
        self.assertTrue(verify_synthetic("message", signature, public))
        self.assertFalse(verify_synthetic("altered", signature, public))

    def test_stake_experiment_runs_100_blocks(self):
        with tempfile.TemporaryDirectory() as folder:
            _, stored = self.account(Path(folder) / "wallets.json", "validator")
            result = stake_experiment(stored, 100)
            self.assertEqual(result["blocks"], 100)
            self.assertEqual(result["final_supply"], 1050)

    def test_wallet_utxo_and_pos_replay(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "wallets.json"
            account, stored = self.account(path, "alice")
            chain = create_pos_chain(stored)
            self.assertEqual(balance(account["address"], chain["utxo"]),
                             {"available": 0, "locked": 50, "total": 50})
            faucet = make_transaction("faucet", [],
                [{"owner": account["address"], "amount": 100, "locked": False}],
                "grant", 1, stored, "faucet:" + account["address"])
            self.assertEqual(validate_transaction(faucet, chain["utxo"])[0], True)
            chain["pending"] = [faucet]
            create_block(chain, [faucet], stored)
            self.assertEqual(verify_chain(chain), "Blockchain is valid")
            self.assertEqual(balance(account["address"], chain["utxo"]),
                             {"available": 110, "locked": 50, "total": 160})
            for attack in attack_copies(chain).values():
                self.assertNotEqual(verify_chain(attack), "Blockchain is valid")


if __name__ == "__main__":
    unittest.main()


# AI-generated Assignment 2 tests.
