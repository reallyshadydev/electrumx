#!/usr/bin/env python3

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, '/workspace')

try:
    from electrumx.lib.coins import Trumpow
    
    print("=== Trumpow Coin Configuration Test ===")
    print(f"Name: {Trumpow.NAME}")
    print(f"Shortname: {Trumpow.SHORTNAME}")
    print(f"Network: {Trumpow.NET}")
    print(f"Genesis Hash: {Trumpow.GENESIS_HASH}")
    print(f"P2PKH Verbyte: {Trumpow.P2PKH_VERBYTE}")
    print(f"P2SH Verbytes: {Trumpow.P2SH_VERBYTES}")
    print(f"RPC Port: {Trumpow.RPC_PORT}")
    print(f"AuxPoW Start Height: {Trumpow.AUX_POW_START_HEIGHT}")
    print(f"AuxPoW Chain ID: {Trumpow.AUX_POW_CHAIN_ID}")
    
    print("\n=== Block Reward Schedule Test ===")
    test_heights = [0, 149999, 150000, 299999, 300000, 449999, 450000, 599999, 
                   600000, 749999, 750000, 899999, 900000, 1049999, 1050000, 1200000]
    
    for height in test_heights:
        reward_satoshis = Trumpow.block_reward(height)
        reward_trmp = reward_satoshis / 100000000
        print(f"Block {height}: {reward_trmp:,.0f} TRMP ({reward_satoshis:,} satoshis)")
    
    print("\n=== Address Configuration ===")
    print(f"P2PKH addresses start with: T (verbyte {Trumpow.P2PKH_VERBYTE[0]})")
    print(f"P2SH addresses start with: D (verbyte {Trumpow.P2SH_VERBYTES[0][0]})")
    
    print("\n✅ Trumpow coin configuration loaded successfully!")
    
except Exception as e:
    print(f"❌ Error loading Trumpow coin: {e}")
    sys.exit(1)