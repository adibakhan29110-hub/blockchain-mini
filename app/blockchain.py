"""
A minimal but complete Proof-of-Work blockchain.

Concepts demonstrated:
- Block structure & hashing (SHA-256)
- Proof-of-Work mining with adjustable difficulty
- Chain validation / tamper detection
- Pending transaction pool + mining rewards
- Simple wallet using RSA-based digital signatures
"""

from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Any, Optional

from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256


# --------------------------------------------------------------------------- #
# Wallet
# --------------------------------------------------------------------------- #
class Wallet:
    """A simple wallet that can sign and verify transactions using RSA keys."""

    def __init__(self):
        self._key = RSA.generate(2048)

    @property
    def public_key(self) -> str:
        return self._key.publickey().export_key().decode()

    @property
    def address(self) -> str:
        return hashlib.sha256(self.public_key.encode()).hexdigest()[:40]

    def sign(self, message: str) -> str:
        h = SHA256.new(message.encode())
        signature = pkcs1_15.new(self._key).sign(h)
        return signature.hex()

    @staticmethod
    def verify(public_key_pem: str, message: str, signature_hex: str) -> bool:
        try:
            key = RSA.import_key(public_key_pem)
            h = SHA256.new(message.encode())
            pkcs1_15.new(key).verify(h, bytes.fromhex(signature_hex))
            return True
        except (ValueError, TypeError):
            return False


# --------------------------------------------------------------------------- #
# Transaction
# --------------------------------------------------------------------------- #
@dataclass
class Transaction:
    sender: str          # wallet address, or "network" for mining rewards
    recipient: str
    amount: float
    timestamp: float = field(default_factory=time.time)
    signature: Optional[str] = None
    sender_public_key: Optional[str] = None

    def to_dict(self, include_signature: bool = True) -> Dict[str, Any]:
        d = asdict(self)
        if not include_signature:
            d.pop("signature", None)
        return d

    def sign_transaction(self, wallet: Wallet):
        if wallet.address != self.sender:
            raise ValueError("Cannot sign a transaction for another wallet")
        self.sender_public_key = wallet.public_key
        message = json.dumps(self.to_dict(include_signature=False), sort_keys=True)
        self.signature = wallet.sign(message)

    def is_valid(self) -> bool:
        if self.sender == "network":
            return True  # mining reward, no signature needed
        if not self.signature or not self.sender_public_key:
            return False
        message = json.dumps(self.to_dict(include_signature=False), sort_keys=True)
        return Wallet.verify(self.sender_public_key, message, self.signature)


# --------------------------------------------------------------------------- #
# Block
# --------------------------------------------------------------------------- #
@dataclass
class Block:
    index: int
    timestamp: float
    transactions: List[Dict[str, Any]]
    previous_hash: str
    nonce: int = 0
    hash: str = ""

    def compute_hash(self) -> str:
        block_string = json.dumps(
            {
                "index": self.index,
                "timestamp": self.timestamp,
                "transactions": self.transactions,
                "previous_hash": self.previous_hash,
                "nonce": self.nonce,
            },
            sort_keys=True,
        ).encode()
        return hashlib.sha256(block_string).hexdigest()


# --------------------------------------------------------------------------- #
# Blockchain
# --------------------------------------------------------------------------- #
class Blockchain:
    def __init__(self, difficulty: int = 4, mining_reward: float = 10.0):
        self.difficulty = difficulty
        self.mining_reward = mining_reward
        self.pending_transactions: List[Transaction] = []
        self.chain: List[Block] = [self._create_genesis_block()]

    # -- setup ------------------------------------------------------------- #
    def _create_genesis_block(self) -> Block:
        genesis = Block(index=0, timestamp=time.time(), transactions=[], previous_hash="0")
        genesis.hash = genesis.compute_hash()
        return genesis

    @property
    def last_block(self) -> Block:
        return self.chain[-1]

    # -- mining -------------------------------------------------------------#
    def _proof_of_work(self, block: Block) -> str:
        target = "0" * self.difficulty
        block.nonce = 0
        computed_hash = block.compute_hash()
        while not computed_hash.startswith(target):
            block.nonce += 1
            computed_hash = block.compute_hash()
        return computed_hash

    def add_transaction(self, transaction: Transaction) -> bool:
        if not transaction.is_valid():
            raise ValueError("Cannot add invalid transaction to the pool")
        self.pending_transactions.append(transaction)
        return True

    def mine_pending_transactions(self, miner_address: str) -> Block:
        reward_tx = Transaction(sender="network", recipient=miner_address, amount=self.mining_reward)
        transactions = [tx.to_dict() for tx in self.pending_transactions] + [reward_tx.to_dict()]

        new_block = Block(
            index=self.last_block.index + 1,
            timestamp=time.time(),
            transactions=transactions,
            previous_hash=self.last_block.hash,
        )
        new_block.hash = self._proof_of_work(new_block)

        self.chain.append(new_block)
        self.pending_transactions = []
        return new_block

    # -- validation ---------------------------------------------------------#
    def is_chain_valid(self) -> bool:
        for i in range(1, len(self.chain)):
            current, previous = self.chain[i], self.chain[i - 1]

            if current.hash != current.compute_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
            if not current.hash.startswith("0" * self.difficulty):
                return False
        return True

    def get_balance(self, address: str) -> float:
        balance = 0.0
        for block in self.chain:
            for tx in block.transactions:
                if tx["recipient"] == address:
                    balance += tx["amount"]
                if tx["sender"] == address:
                    balance -= tx["amount"]
        return balance

    # -- serialization --------------------------------------------------- #
    def to_dict(self) -> List[Dict[str, Any]]:
        return [asdict(b) for b in self.chain]
