import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

import pytest
from blockchain import Blockchain, Transaction, Wallet


def test_genesis_block_created():
    chain = Blockchain(difficulty=2)
    assert len(chain.chain) == 1
    assert chain.chain[0].index == 0


def test_mining_produces_valid_hash():
    chain = Blockchain(difficulty=3)
    block = chain.mine_pending_transactions("miner1")
    assert block.hash.startswith("0" * 3)


def test_chain_is_valid_after_mining():
    chain = Blockchain(difficulty=3)
    chain.mine_pending_transactions("miner1")
    chain.mine_pending_transactions("miner2")
    assert chain.is_chain_valid() is True


def test_tampering_invalidates_chain():
    chain = Blockchain(difficulty=3)
    chain.mine_pending_transactions("miner1")
    chain.chain[0].transactions = [{"sender": "x", "recipient": "y", "amount": 1000}]
    assert chain.is_chain_valid() is False


def test_transaction_signing_and_verification():
    alice = Wallet()
    bob = Wallet()
    tx = Transaction(sender=alice.address, recipient=bob.address, amount=5)
    tx.sign_transaction(alice)
    assert tx.is_valid() is True


def test_invalid_signature_rejected():
    alice = Wallet()
    mallory = Wallet()
    bob = Wallet()

    tx = Transaction(sender=alice.address, recipient=bob.address, amount=5)
    tx.sign_transaction(alice)
    # Tamper with amount after signing -> signature should no longer match
    tx.amount = 500
    assert tx.is_valid() is False


def test_balance_tracking():
    chain = Blockchain(difficulty=2, mining_reward=10)
    alice = Wallet()
    bob = Wallet()

    chain.mine_pending_transactions(alice.address)
    assert chain.get_balance(alice.address) == 10

    tx = Transaction(sender=alice.address, recipient=bob.address, amount=4)
    tx.sign_transaction(alice)
    chain.add_transaction(tx)
    chain.mine_pending_transactions(bob.address)

    assert chain.get_balance(alice.address) == 6
    assert chain.get_balance(bob.address) == 4 + 10  # received tx + mining reward


if __name__ == "__main__":
    sys.exit(pytest.main([__file__, "-v"]))
