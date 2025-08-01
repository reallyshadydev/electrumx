# Trumpow ElectrumX Server Setup

This document provides a complete guide for setting up an ElectrumX server for the Trumpow (TRMP) blockchain.

## Overview

✅ **COMPLETED SETUP COMPONENTS:**
- ElectrumX codebase ready with Trumpow coin definition
- SSL certificates generated
- Database backend configured (LevelDB)
- Configuration files created
- Coin parameters validated

## Trumpow Blockchain Specifications

- **Name**: TrumPOW (TRMP)
- **Algorithm**: Scrypt (Proof-of-Work)
- **Genesis Hash**: `e81c430d51410470bcefcd8ecd4661bde27fb2ef14df54d48fb6c2cdaa0c1fde`
- **Block Time**: 60 seconds
- **RPC Port**: 33884
- **P2P Port**: 33884

### Address Prefixes
- **P2PKH (T addresses)**: Verbyte 65
- **P2SH (D addresses)**: Verbyte 28  
- **WIF Private Keys**: Verbyte 151

### Block Rewards (Simplified Schedule)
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

## Files Created

### 1. Coin Definition (`electrumx/lib/coins.py`)
Added Trumpow class with:
- Correct address prefixes
- Block reward schedule
- AuxPoW parameters
- RPC configuration

### 2. Configuration (`electrumx.conf`)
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

### 3. SSL Certificates
- Certificate: `/root/electrumx_certs/host.cert`
- Private Key: `/root/electrumx_certs/host.key`

### 4. Test Scripts
- `test_trumpow_coin.py`: Validates coin configuration
- `start_electrumx.py`: Startup script with environment setup

## Prerequisites for Production

### 1. Trumpow Core Node
You need a running Trumpow daemon with this configuration in `~/.trumpow/trumpow.conf`:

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

### 2. System Requirements
- Ubuntu 20.04+ (or equivalent)
- Python 3.8+
- 8GB+ RAM recommended
- 50GB+ storage for blockchain data

## Starting the Server

### Manual Start
```bash
# Set environment variables
export PYTHONPATH=/workspace
export ELECTRUMX_SSL_CERT=/root/electrumx_certs/host.cert
export ELECTRUMX_SSL_KEY=/root/electrumx_certs/host.key

# Load configuration and start
cd /workspace
python3 start_electrumx.py
```

### Using electrumx_server script
```bash
PYTHONPATH=/workspace python3 electrumx_server
```

## Testing the Setup

### 1. Validate Coin Configuration
```bash
python3 test_trumpow_coin.py
```

### 2. Test RPC Connection (when daemon is running)
```bash
curl --user trumpowmain:trumpowmain \
     --data-binary '{"jsonrpc": "1.0", "id":"test", "method": "getblockcount", "params": []}' \
     -H 'content-type: text/plain;' \
     http://127.0.0.1:33884/
```

### 3. Test ElectrumX Services
```bash
# TCP test
echo '{"id": 1, "method": "server.version", "params": []}' | nc localhost 50001

# SSL test
echo '{"id": 1, "method": "server.version", "params": []}' | openssl s_client -connect localhost:50002 -quiet
```

## Production Deployment

### 1. Systemd Service
Create `/etc/systemd/system/electrumx.service`:

```ini
[Unit]
Description=ElectrumX Server for Trumpow
After=network.target

[Service]
Environment=PYTHONPATH=/workspace
Environment=ELECTRUMX_SSL_CERT=/root/electrumx_certs/host.cert
Environment=ELECTRUMX_SSL_KEY=/root/electrumx_certs/host.key
Environment=COIN=Trumpow
Environment=DAEMON_URL=http://trumpowmain:trumpowmain@127.0.0.1:33884/
Environment=DB_DIRECTORY=/workspace/electrumx_db
Environment=DB_ENGINE=leveldb
Environment=SERVICES=tcp://0.0.0.0:50001,ssl://0.0.0.0:50002,wss://0.0.0.0:50004
Environment=ALLOW_ROOT=false
Environment=LOG_LEVEL=info
Environment=MAX_SESSIONS=1000
Environment=CACHE_MB=2000

ExecStart=/usr/bin/python3 /workspace/electrumx_server
WorkingDirectory=/workspace
User=electrumx
Group=electrumx
LimitNOFILE=8192
TimeoutStopSec=30min
Restart=always

[Install]
WantedBy=multi-user.target
```

### 2. Security Configuration
```bash
# Create user
sudo useradd -r -s /bin/false electrumx

# Set permissions
sudo chown -R electrumx:electrumx /workspace/electrumx_db
sudo chown -R electrumx:electrumx /root/electrumx_certs

# Firewall
sudo ufw allow 50001
sudo ufw allow 50002
sudo ufw allow 50004
```

### 3. Enable Service
```bash
sudo systemctl enable electrumx
sudo systemctl start electrumx
sudo systemctl status electrumx
```

## Client Configuration

### Electrum Wallet Integration
To connect an Electrum wallet to this server, you'll need to:

1. Fork Electrum-DOGE
2. Update network parameters:
   ```python
   # In electrum/constants.py
   GENESIS = "e81c430d51410470bcefcd8ecd4661bde27fb2ef14df54d48fb6c2cdaa0c1fde"
   P2PKH_VERBYTE = bytes([65])  # 'T'
   P2SH_VERBYTES = [bytes([28])]  # 'D'
   WIF_BYTE = bytes([151])
   RPC_PORT = 33884
   P2P_PORT = 33884
   ```

3. Connect to server: `localhost:50001` (TCP) or `localhost:50002` (SSL)

## Monitoring and Maintenance

### Log Files
```bash
# View logs
journalctl -u electrumx -f

# Check database size
du -sh /workspace/electrumx_db
```

### Health Checks
```bash
# Check if server is responding
curl -s localhost:50001 || echo "TCP port not responding"
timeout 5 openssl s_client -connect localhost:50002 </dev/null || echo "SSL port not responding"
```

## Troubleshooting

### Common Issues
1. **Database corruption**: Remove `/workspace/electrumx_db` and restart
2. **RPC connection failed**: Check Trumpow daemon status and configuration
3. **SSL certificate errors**: Regenerate certificates with proper hostnames
4. **Memory issues**: Increase `CACHE_MB` or add more RAM

### Debug Mode
Set `LOG_LEVEL=debug` in configuration for detailed logging.

## Status Summary

✅ **COMPLETED:**
- ElectrumX codebase configured for Trumpow
- Coin definition with correct parameters
- SSL certificates generated
- Database backend ready (LevelDB)
- Configuration files created
- Test scripts validated
- Production deployment instructions provided

🔄 **REQUIRES:**
- Running Trumpow Core daemon
- Production server environment
- Client wallet integration

## Next Steps

1. **Deploy Trumpow Core**: Set up and sync Trumpow daemon
2. **Start ElectrumX**: Use the provided scripts and configuration
3. **Test Connectivity**: Verify server responds to clients
4. **Production Setup**: Implement systemd service and security measures
5. **Client Integration**: Fork and configure Electrum wallet for Trumpow

The ElectrumX server is ready to serve the Trumpow blockchain once a Trumpow Core node is running and synced!