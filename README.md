# ⛓️ Mini Blockchain Platform

> A production-inspired blockchain implementation built from scratch using Python and Flask, demonstrating the core principles behind decentralized ledger technology, Proof-of-Work consensus, cryptographic security, and digital asset transactions through an interactive REST API.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge\&logo=python)
![Flask](https://img.shields.io/badge/Flask-REST%20API-black?style=for-the-badge\&logo=flask)
![Blockchain](https://img.shields.io/badge/Blockchain-Proof%20of%20Work-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## Overview

Mini Blockchain is an educational yet feature-rich blockchain platform designed to demonstrate how modern cryptocurrencies such as Bitcoin function internally.

Instead of relying on blockchain frameworks, every major component has been implemented from scratch, allowing developers to understand block creation, hashing, mining, transaction validation, wallet generation, digital signatures, and chain verification.

The project exposes these capabilities through a Flask REST API, making it easy to experiment with blockchain operations using Postman, cURL, or any frontend application.

Whether you're learning blockchain development, studying distributed systems, or building blockchain-powered applications, this project provides a solid foundation.

---

## Key Features

### Blockchain Core

* Complete blockchain implementation from scratch
* SHA-256 cryptographic hashing
* Adjustable Proof-of-Work mining algorithm
* Configurable mining difficulty
* Automatic block generation
* Timestamped immutable blocks
* Previous block hash linking
* Block integrity verification

### Cryptography

* RSA Public/Private Key wallet generation
* Digital transaction signing
* Signature verification before transaction acceptance
* SHA-256 secure hashing
* Cryptographically secure wallet creation

### Transaction Management

* Pending transaction pool (Mempool)
* Mining reward system
* Secure peer-to-peer style transfers
* Balance calculation
* Transaction history
* Transaction validation before mining

### Chain Validation

* Blockchain integrity verification
* Tamper detection
* Hash consistency checks
* Previous hash validation
* Proof-of-Work verification

### REST API

* Wallet creation
* Transaction submission
* Mining endpoints
* Balance lookup
* Chain explorer
* Blockchain validation
* JSON-based communication
* Easy Postman/cURL integration

### Developer Friendly

* Modular architecture
* Well-organized source code
* Unit tests using PyTest
* Simple CLI demonstration
* VS Code debugging support
* Easy to extend for advanced blockchain concepts

---

# Technology Stack

| Category      | Technologies |
| ------------- | ------------ |
| Language      | Python 3.x   |
| Web Framework | Flask        |
| Cryptography  | PyCryptodome |
| Hashing       | SHA-256      |
| Testing       | PyTest       |
| API Format    | REST + JSON  |
| Development   | VS Code      |

---

# Project Architecture

```
blockchain-mini/
│
├── app/
│   ├── blockchain.py        # Core blockchain engine
│   ├── api.py               # Flask REST API
│   ├── demo.py              # CLI demonstration
│
├── tests/
│   └── test_blockchain.py   # Unit tests
│
├── .vscode/
│   └── launch.json          # Debug configurations
│
├── requirements.txt
├── README.md
└── LICENSE
```

---

# How the Blockchain Works

The blockchain follows a simplified Bitcoin-inspired architecture.

1. Users generate RSA wallets.
2. Wallets create digitally signed transactions.
3. Transactions enter the pending transaction pool.
4. Miners solve a Proof-of-Work puzzle.
5. A new block is created.
6. The block is linked using the previous block's hash.
7. The blockchain validates itself after every new block.

Every block contains:

* Block Index
* Timestamp
* Transactions
* Previous Hash
* Nonce
* Current Hash

This creates an immutable chain where changing one block invalidates every subsequent block.

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/blockchain-mini.git

cd blockchain-mini
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the CLI Demonstration

The demo showcases the entire blockchain workflow automatically.

```bash
python app/demo.py
```

The demonstration performs the following:

* Creates two wallets
* Generates RSA key pairs
* Mines the Genesis reward
* Sends a signed transaction
* Mines pending transactions
* Displays wallet balances
* Validates the blockchain
* Simulates blockchain tampering
* Demonstrates chain validation failure

This is the quickest way to understand how the blockchain operates.

---

# Running the REST API

Start the Flask server

```bash
python app/api.py
```

Server

```
http://localhost:5000
```

---

# REST API Endpoints

## Create Wallet

```http
POST /wallet/new
```

Generates a new RSA wallet with public/private keys.

---

## Submit Transaction

```http
POST /transactions/new
```

Creates and signs a new blockchain transaction.

---

## Mine Block

```http
POST /mine
```

Performs Proof-of-Work mining and adds a new block to the blockchain.

---

## Check Balance

```http
GET /balance/<wallet_address>
```

Returns the current wallet balance.

---

## Retrieve Blockchain

```http
GET /chain
```

Returns the complete blockchain in JSON format.

---

## Validate Chain

```http
GET /chain/validate
```

Checks whether the blockchain has been modified or corrupted.

---
 ##  Example API Workflow

Create Wallet A

```bash
 curl -X POST http://localhost:5000/wallet/new
```

Create Wallet B

```bash
curl -X POST http://localhost:5000/wallet/new
```

Mine reward for Wallet A

```bash
curl -X POST http://localhost:5000/mine \
-H "Content-Type: application/json" \
-d '{"miner_address":"<WALLET_A>"}'
```

Transfer coins

```bash
curl -X POST http://localhost:5000/transactions/new \
-H "Content-Type: application/json" \
-d '{"sender":"<WALLET_A>","recipient":"<WALLET_B>","amount":5}'
```

Mine pending transactions

```bash
curl -X POST http://localhost:5000/mine \
-H "Content-Type: application/json" \
-d '{"miner_address":"<WALLET_B>"}'
```

Check balances

```bash
curl http://localhost:5000/balance/<WALLET_A>
```

```bash
curl http://localhost:5000/balance/<WALLET_B>
```

Retrieve blockchain

```bash
curl http://localhost:5000/chain
```

Validate blockchain

```bash
curl http://localhost:5000/chain/validate
```

---

# Running Tests

Execute all unit tests

```bash
pytest tests/ -v
```

Tests cover:

* Block creation
* Blockchain validation
* Mining
* Transaction verification
* Wallet operations
* Balance calculation
* Tampering detection

---

# Security Features

* SHA-256 block hashing
* RSA digital signatures
* Transaction authentication
* Proof-of-Work consensus
* Chain integrity validation
* Previous hash verification
* Immutable ledger structure

---

# Future Improvements

Some ideas for expanding the platform include:

* Persistent blockchain storage using SQLite or PostgreSQL
* Peer-to-peer node communication
* Longest-chain consensus algorithm
* Multi-node synchronization
* UTXO transaction model
* Smart contract execution
* Merkle Tree implementation
* Wallet authentication
* Transaction fees
* Mining pools
* Docker support
* Kubernetes deployment
* React or Next.js blockchain explorer
* WebSocket-based live updates
* JWT authentication
* Block explorer dashboard
* NFT simulation
* Token creation module

---

# Educational Objectives

This project demonstrates practical implementation of:

* Blockchain Architecture
* Distributed Ledger Concepts
* Proof-of-Work Consensus
* Cryptographic Hash Functions
* RSA Public-Key Cryptography
* Digital Signatures
* REST API Development
* Secure Transaction Processing
* Blockchain Validation
* Python Backend Development

---

# Development Environment

Visual Studio Code users can simply open the project folder and select the Python virtual environment.

Preconfigured launch profiles are included for:

* Blockchain CLI Demo
* Flask REST API

This enables one-click debugging without additional configuration.

---

# License

This project is released under the MIT License.

You are free to use, modify, and distribute it for educational and personal projects.

---

## Author

Developed as an educational blockchain implementation to demonstrate the internal mechanics of decentralized ledger technology, cryptographic security, and Proof-of-Work consensus using Python and Flask.
