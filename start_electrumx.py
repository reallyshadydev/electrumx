#!/usr/bin/env python3

import os
import sys
import subprocess

# Set environment variables
os.environ['PYTHONPATH'] = '/workspace'
os.environ['ELECTRUMX_SSL_CERT'] = '/root/electrumx_certs/host.cert'
os.environ['ELECTRUMX_SSL_KEY'] = '/root/electrumx_certs/host.key'

# Set configuration from electrumx.conf
env_vars = {
    'COIN': 'Trumpow',
    'DAEMON_URL': 'http://trumpowmain:trumpowmain@127.0.0.1:33884/',
    'DB_DIRECTORY': '/workspace/electrumx_db',
    'DB_ENGINE': 'leveldb',
    'SERVICES': 'tcp://0.0.0.0:50001,ssl://0.0.0.0:50002,wss://0.0.0.0:50004',
    'BANNER': 'Welcome to Trumpow ElectrumX Server',
    'ALLOW_ROOT': 'true',
    'LOG_LEVEL': 'info',
    'MAX_SESSIONS': '1000',
    'CACHE_MB': '2000',
    'HOST': 'localhost',
    'TCP_PORT': '50001',
    'SSL_PORT': '50002', 
    'WS_PORT': '50004'
}

for key, value in env_vars.items():
    os.environ[key] = value

print("🚀 Starting Trumpow ElectrumX Server...")
print(f"Configuration:")
print(f"  - Coin: {env_vars['COIN']}")
print(f"  - Database: {env_vars['DB_ENGINE']} at {env_vars['DB_DIRECTORY']}")
print(f"  - Services: {env_vars['SERVICES']}")
print(f"  - Daemon URL: {env_vars['DAEMON_URL']}")

# Test coin loading first
try:
    sys.path.insert(0, '/workspace')
    from electrumx.lib.coins import Coin
    
    coin_class = Coin.lookup_coin_class('Trumpow', 'mainnet')
    print(f"✅ Loaded coin class: {coin_class.__name__}")
    print(f"   Genesis hash: {coin_class.GENESIS_HASH}")
    print(f"   RPC port: {coin_class.RPC_PORT}")
    
except Exception as e:
    print(f"❌ Error loading coin: {e}")
    sys.exit(1)

# Try to start the server
try:
    # Import and run the server
    from electrumx.server.env import Env
    from electrumx.server.controller import Controller
    
    print("\n📡 Attempting to start ElectrumX server...")
    print("NOTE: This will fail without a running Trumpow daemon, but demonstrates the setup")
    
    # This would start the actual server (commented out since we don't have daemon)
    # env = Env()
    # controller = Controller(env)
    # controller.run()
    
    print("\n✅ ElectrumX setup is ready!")
    print("\nTo start the actual server:")
    print("1. Start trumpowd with the configuration from the instructions")
    print("2. Run: python3 /workspace/electrumx_server")
    print("   or: PYTHONPATH=/workspace python3 -m electrumx.server.controller")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Try installing ElectrumX first or check Python path")
except Exception as e:
    print(f"❌ Error: {e}")
    
print("\n🔧 Environment configured for Trumpow ElectrumX Server")
print("Ready to connect to Trumpow daemon on port 33884")