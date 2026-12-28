"""RSA signatures over the imported Assignment 1 SHA-256 function."""
from sha256_hash import sha256
from task1_rsa import decrypt, encrypt, generate_keypair


def _digest_number(message):
    return int(sha256(message), 16)


def sign_synthetic(message, private_key):
    """Return a textbook RSA signature for an educational demonstration."""
    return decrypt(_digest_number(message), private_key)


def verify_synthetic(message, signature, public_key):
    try:
        return encrypt(signature, public_key) == _digest_number(message)
    except (ValueError, TypeError):
        return False


def demo():
    public_key, private_key = generate_keypair(512)
    other_public, _ = generate_keypair(512)
    signature = sign_synthetic("assignment 2", private_key)
    return {
        "valid": verify_synthetic("assignment 2", signature, public_key),
        "altered_message": verify_synthetic("assignment 2!", signature, public_key),
        "wrong_public_key": verify_synthetic("assignment 2", signature, other_public),
    }


# Task 2 synthetic signatures by Codex.
