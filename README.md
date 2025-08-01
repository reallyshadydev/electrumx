# Trumpow ElectrumX Server

A high-performance ElectrumX server implementation for the Trumpow (TRMP) blockchain, providing Electrum protocol support for wallets and applications.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Trumpow Blockchain Specifications](#trumpow-blockchain-specifications)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [RPC Interface](#rpc-interface)
- [Testing](#testing)
- [Production Deployment](#production-deployment)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

## Overview

This ElectrumX server provides a lightweight interface to the Trumpow blockchain, allowing Electrum-compatible wallets to connect and interact with the network without downloading the full blockchain. It implements the [Electrum JSON-RPC protocol](https://electrumx.readthedocs.io/en/latest/protocol.html) and provides real-time blockchain data access.

### Key Components

- **ElectrumX Core**: High-performance async server implementation
- **Trumpow Integration**: Custom coin definition with proper parameters
- **Multiple Protocols**: TCP, SSL, WebSocket support
- **Database Backend**: LevelDB for efficient data storage
- **SSL Support**: Built-in SSL certificate management

## Features

- ✅ Full Electrum protocol compatibility
- ✅ Real-time blockchain synchronization
- ✅ Multiple connection protocols (TCP, SSL, WebSocket)
- ✅ Advanced caching for optimal performance
- ✅ AuxPoW support for merged mining
- ✅ Session management and rate limiting
- ✅ Comprehensive monitoring and logging
- ✅ Production-ready systemd integration

## Trumpow Blockchain Specifications

### Network Parameters
- **Name**: TrumPOW (TRMP)
- **Algorithm**: Scrypt (Proof-of-Work)
- **Genesis Hash**: `e81c430d51410470bcefcd8ecd4661bde27fb2ef14df54d48fb6c2cdaa0c1fde`
- **Block Time**: 60 seconds
- **RPC Port**: 33884
- **P2P Port**: 33884

### Address System
- **P2PKH (T addresses)**: Verbyte 65
- **P2SH (D addresses)**: Verbyte 28  
- **WIF Private Keys**: Verbyte 151

### Block Rewards
- **Halving Interval**: 150,000 blocks
- **Initial Reward**: 1,000,000 TRMP
- **Final Reward**: 10,000 TRMP (after block 1,050,000)

| Block Range | Reward (TRMP) |
|-------------|---------------|
| 0 - 149,999 | 1,000,000 |
| 150,000 - 299,999 | 500,000 |
| 300,000 - 449,999 | 250,000 |
| 450,000 - 599,999 | 125,000 |
| 600,000 - 749,999 | 62,500 |
| 750,000 - 899,999 | 31,250 |
| 900,000 - 1,049,999 | 15,625 |
| 1,050,000+ | 10,000 |

### AuxPoW Configuration
- **Start Height**: 60,000
- **Chain ID**: 168 (0x00A8)

## Installation

### Prerequisites

1. **System Requirements**
   ```bash
   # Ubuntu 20.04+ or equivalent
   sudo apt update
   sudo apt install python3 python3-pip python3-dev build-essential
   ```

2. **Python Dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```

3. **Trumpow Core Node**
   
   You need a running Trumpow daemon. Configure `~/.trumpow/trumpow.conf`:
   ```ini
   rpcuser=trumpowmain
   rpcpassword=trumpowmain
   rpcport=33884
   txindex=1
   dns=1
   irc=1
   listen=1
   rpcallowip=127.0.0.1
   dnsseed=1
   daemon=1
   server=1
   debug=0
   ```

### Quick Installation

```bash
# Clone and setup
git clone <repository-url>
cd electrumx-trumpow

# Install dependencies
pip3 install -r requirements.txt

# Install ElectrumX
python3 setup.py install

# Verify installation
python3 test_trumpow_coin.py
```

## Configuration

### Environment Variables

The server is configured through environment variables. Key settings:

```bash
# Required
export COIN=Trumpow
export DAEMON_URL=http://trumpowmain:trumpowmain@127.0.0.1:33884/
export DB_DIRECTORY=/workspace/electrumx_db
export DB_ENGINE=leveldb

# Services (choose protocols and ports)
export SERVICES=tcp://0.0.0.0:50001,ssl://0.0.0.0:50002,wss://0.0.0.0:50004

# SSL Configuration
export ELECTRUMX_SSL_CERT=/path/to/host.cert
export ELECTRUMX_SSL_KEY=/path/to/host.key

# Performance tuning
export CACHE_MB=2000
export MAX_SESSIONS=1000
export LOG_LEVEL=info

# Optional
export BANNER="Welcome to Trumpow ElectrumX Server"
export REPORT_SERVICES=tcp://your-domain.com:50001,ssl://your-domain.com:50002
```

### Configuration File

Alternatively, use `electrumx.conf`:
```ini
COIN=Trumpow
DAEMON_URL=http://trumpowmain:trumpowmain@127.0.0.1:33884/
DB_DIRECTORY=/workspace/electrumx_db
DB_ENGINE=leveldb
SERVICES=tcp://0.0.0.0:50001,ssl://0.0.0.0:50002,wss://0.0.0.0:50004
BANNER=Welcome to Trumpow ElectrumX Server
ALLOW_ROOT=true
LOG_LEVEL=info
MAX_SESSIONS=1000
CACHE_MB=2000
```

## Usage

### Starting the Server

#### Method 1: Direct Python Execution
```bash
export PYTHONPATH=/workspace
python3 electrumx_server
```

#### Method 2: Using the Startup Script
```bash
python3 start_electrumx.py
```

#### Method 3: Manual Environment Setup
```bash
# Set environment
export PYTHONPATH=/workspace
export ELECTRUMX_SSL_CERT=/root/electrumx_certs/host.cert
export ELECTRUMX_SSL_KEY=/root/electrumx_certs/host.key

# Load config and start
source electrumx.conf
python3 electrumx_server
```

### Service Endpoints

The server provides multiple protocols on different ports:

- **TCP**: `tcp://localhost:50001` - Plaintext JSON-RPC
- **SSL**: `ssl://localhost:50002` - SSL-encrypted JSON-RPC  
- **WebSocket**: `ws://localhost:50004` - WebSocket JSON-RPC
- **Secure WebSocket**: `wss://localhost:50004` - SSL WebSocket JSON-RPC

## API Endpoints

The server implements the complete Electrum protocol. Here are the main endpoints:

### Blockchain Methods

#### Block Information
```json
// Get block header
{"id": 1, "method": "blockchain.block.header", "params": [12345]}

// Get multiple headers
{"id": 1, "method": "blockchain.block.headers", "params": [12345, 10]}
```

#### Transaction Operations
```json
// Get transaction
{"id": 1, "method": "blockchain.transaction.get", "params": ["tx_hash", true]}

// Broadcast transaction
{"id": 1, "method": "blockchain.transaction.broadcast", "params": ["raw_tx_hex"]}

// Get transaction merkle proof
{"id": 1, "method": "blockchain.transaction.get_merkle", "params": ["tx_hash", 12345]}

// Get transaction by position
{"id": 1, "method": "blockchain.transaction.id_from_pos", "params": [12345, 0]}
```

#### Address/Script Hash Operations
```json
// Get balance
{"id": 1, "method": "blockchain.scripthash.get_balance", "params": ["script_hash"]}

// Get transaction history
{"id": 1, "method": "blockchain.scripthash.get_history", "params": ["script_hash"]}

// Get mempool transactions
{"id": 1, "method": "blockchain.scripthash.get_mempool", "params": ["script_hash"]}

// List unspent outputs
{"id": 1, "method": "blockchain.scripthash.listunspent", "params": ["script_hash"]}

// Subscribe to address changes
{"id": 1, "method": "blockchain.scripthash.subscribe", "params": ["script_hash"]}

// Unsubscribe from address
{"id": 1, "method": "blockchain.scripthash.unsubscribe", "params": ["script_hash"]}
```

#### Network Information
```json
// Subscribe to new blocks
{"id": 1, "method": "blockchain.headers.subscribe", "params": []}

// Get fee estimation
{"id": 1, "method": "blockchain.estimatefee", "params": [6]}

// Get relay fee
{"id": 1, "method": "blockchain.relayfee", "params": []}
```

### Server Methods

#### Server Information
```json
// Get server version
{"id": 1, "method": "server.version", "params": ["Electrum 3.0", "1.4"]}

// Get server features
{"id": 1, "method": "server.features", "params": []}

// Get server banner
{"id": 1, "method": "server.banner", "params": []}

// Get donation address
{"id": 1, "method": "server.donation_address", "params": []}

// Ping server
{"id": 1, "method": "server.ping", "params": []}
```

#### Peer Discovery
```json
// Subscribe to peers
{"id": 1, "method": "server.peers.subscribe", "params": []}

// Add peer
{"id": 1, "method": "server.add_peer", "params": [{"features": "...", "ip": "..."}]}
```

### Connection Examples

#### TCP Connection
```bash
echo '{"id": 1, "method": "server.version", "params": []}' | nc localhost 50001
```

#### SSL Connection
```bash
echo '{"id": 1, "method": "server.version", "params": []}' | openssl s_client -connect localhost:50002 -quiet
```

#### cURL WebSocket
```bash
# WebSocket connections require a WebSocket client
# Example with websocat:
echo '{"id": 1, "method": "server.version", "params": []}' | websocat ws://localhost:50004
```

## RPC Interface

### Management Commands

The server provides an RPC interface for management on port 8000 (configurable):

```bash
# Get server status
./electrumx_rpc getinfo

# View sessions
./electrumx_rpc sessions

# View peer groups
./electrumx_rpc groups

# Add peer
./electrumx_rpc add_peer "peer.example.com v1.0 s50002 t50001"

# Disconnect sessions
./electrumx_rpc disconnect all

# Change daemon URL
./electrumx_rpc daemon_url http://new-daemon:33884/

# Stop server
./electrumx_rpc stop
```

### RPC Response Examples

#### Server Info
```json
{
    "coin": "Trumpow",
    "daemon": "127.0.0.1:33884/",
    "daemon height": 125000,
    "db height": 125000,
    "groups": 245,
    "history cache": "50,123 lookups 12,456 hits 500 entries",
    "merkle cache": "1,234 lookups 234 hits 890 entries",
    "peers": {
        "bad": 0,
        "good": 15,
        "never": 2,
        "stale": 1,
        "total": 18
    },
    "pid": 12345,
    "request counts": {
        "blockchain.scripthash.subscribe": 15234,
        "blockchain.scripthash.get_history": 8901,
        "blockchain.transaction.get": 4567,
        "server.version": 234
    },
    "sessions": 42,
    "tx hashes cache": "2,345 lookups 1,234 hits 567 entries",
    "uptime": "2 days, 5:23:45",
    "version": "ElectrumX 1.16.0"
}
```

## Testing

### Validate Installation
```bash
# Test coin configuration
python3 test_trumpow_coin.py

# Test daemon connection
python3 verify_setup.py
```

### Test RPC Connection
```bash
# Test Trumpow daemon
curl --user trumpowmain:trumpowmain \
     --data-binary '{"jsonrpc": "1.0", "id":"test", "method": "getblockcount", "params": []}' \
     -H 'content-type: text/plain;' \
     http://127.0.0.1:33884/
```

### Test ElectrumX Services
```bash
# Test TCP
echo '{"id": 1, "method": "server.version", "params": []}' | nc localhost 50001

# Test SSL
echo '{"id": 1, "method": "server.version", "params": []}' | openssl s_client -connect localhost:50002 -quiet

# Test server info
./electrumx_rpc getinfo
```

## Production Deployment

### Systemd Service

Create `/etc/systemd/system/electrumx.service`:

```ini
[Unit]
Description=ElectrumX Server for Trumpow
After=network.target trumpowd.service

[Service]
Type=simple
User=electrumx
Group=electrumx
WorkingDirectory=/opt/electrumx
Environment=PYTHONPATH=/opt/electrumx
Environment=COIN=Trumpow
Environment=DAEMON_URL=http://trumpowmain:trumpowmain@127.0.0.1:33884/
Environment=DB_DIRECTORY=/var/lib/electrumx/db
Environment=DB_ENGINE=leveldb
Environment=SERVICES=tcp://0.0.0.0:50001,ssl://0.0.0.0:50002
Environment=SSL_CERTFILE=/etc/electrumx/server.crt
Environment=SSL_KEYFILE=/etc/electrumx/server.key
Environment=CACHE_MB=4000
Environment=MAX_SESSIONS=2000
Environment=LOG_LEVEL=info
Environment=BANNER=Trumpow ElectrumX Production Server

ExecStart=/usr/bin/python3 electrumx_server
Restart=always
RestartSec=30
TimeoutStopSec=300
LimitNOFILE=65536

# Security settings
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/electrumx

[Install]
WantedBy=multi-user.target
```

### Setup Commands
```bash
# Create user
sudo useradd -r -s /bin/false electrumx

# Create directories
sudo mkdir -p /var/lib/electrumx/db
sudo mkdir -p /etc/electrumx

# Set permissions
sudo chown -R electrumx:electrumx /var/lib/electrumx
sudo chown -R electrumx:electrumx /etc/electrumx

# Install and enable service
sudo systemctl enable electrumx
sudo systemctl start electrumx
sudo systemctl status electrumx
```

### Firewall Configuration
```bash
# Open required ports
sudo ufw allow 50001/tcp  # TCP
sudo ufw allow 50002/tcp  # SSL
sudo ufw allow 50004/tcp  # WebSocket

# For management (restrict to localhost)
sudo ufw allow from 127.0.0.1 to any port 8000
```

### SSL Certificate Setup
```bash
# Generate self-signed certificate
sudo openssl req -x509 -newkey rsa:4096 -keyout /etc/electrumx/server.key \
    -out /etc/electrumx/server.crt -days 365 -nodes \
    -subj "/C=US/ST=State/L=City/O=Organization/OU=OrgUnit/CN=your-domain.com"

# Set permissions
sudo chown electrumx:electrumx /etc/electrumx/server.*
sudo chmod 600 /etc/electrumx/server.key
sudo chmod 644 /etc/electrumx/server.crt
```

## Monitoring

### Log Management
```bash
# View logs
sudo journalctl -u electrumx -f

# View last 100 lines
sudo journalctl -u electrumx -n 100

# View logs from specific date
sudo journalctl -u electrumx --since "2024-01-01"
```

### Health Checks
```bash
# Check service status
systemctl status electrumx

# Test connectivity
./electrumx_rpc getinfo

# Check database size
du -sh /var/lib/electrumx/db

# Monitor connections
./electrumx_rpc sessions
```

### Performance Monitoring
```bash
# Real-time stats
watch -n 5 './electrumx_rpc getinfo'

# Connection monitoring
./electrumx_rpc groups

# Memory usage
ps aux | grep electrumx
```

## Troubleshooting

### Common Issues

#### 1. Database Corruption
```bash
# Stop service
sudo systemctl stop electrumx

# Remove database
sudo rm -rf /var/lib/electrumx/db/*

# Restart service (will rebuild)
sudo systemctl start electrumx
```

#### 2. RPC Connection Failed
```bash
# Check Trumpow daemon
trumpow-cli getblockcount

# Verify daemon config
cat ~/.trumpow/trumpow.conf

# Test connection
curl --user trumpowmain:trumpowmain \
     --data-binary '{"method": "getblockcount"}' \
     http://127.0.0.1:33884/
```

#### 3. SSL Certificate Issues
```bash
# Regenerate certificates
sudo openssl req -x509 -newkey rsa:4096 -keyout /etc/electrumx/server.key \
    -out /etc/electrumx/server.crt -days 365 -nodes

# Restart service
sudo systemctl restart electrumx
```

#### 4. Memory Issues
```bash
# Increase cache size
sudo systemctl edit electrumx

# Add override:
[Service]
Environment=CACHE_MB=8000

# Reload and restart
sudo systemctl daemon-reload
sudo systemctl restart electrumx
```

#### 5. Debug Mode
```bash
# Enable debug logging
sudo systemctl edit electrumx

# Add:
[Service]
Environment=LOG_LEVEL=debug

# Apply changes
sudo systemctl daemon-reload
sudo systemctl restart electrumx
```

### Log Analysis
```bash
# Find errors
sudo journalctl -u electrumx | grep ERROR

# Find connection issues
sudo journalctl -u electrumx | grep -i "connect"

# Monitor sync progress
sudo journalctl -u electrumx | grep -i "height"
```

## Development

### Contributing
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

### Testing Changes
```bash
# Run test suite
python3 -m pytest tests/

# Test specific coin
python3 test_trumpow_coin.py

# Validate setup
python3 verify_setup.py
```

## License

This project is licensed under the MIT License - see the [LICENCE](LICENCE) file for details.

## Support

- **Documentation**: [ElectrumX Docs](https://electrumx.readthedocs.io/)
- **Issues**: Submit via GitHub Issues
- **Community**: Join the Trumpow community channels

## Acknowledgments

- Neil Booth for the original ElectrumX implementation
- The Electrum development team
- The Trumpow blockchain community