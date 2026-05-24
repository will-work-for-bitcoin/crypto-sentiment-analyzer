#!/usr/bin/env python3
"""Crypto Sentiment Analyzer - Market sentiment analysis tool

Usage:
    python crypto-sentiment-analyzer.py
    python crypto-sentiment-analyzer.py --export

Support: https://github.com/will-work-for-bitcoin/crypto-sentiment-analyzer
BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import sys, json
from datetime import datetime

def display():
    print("CRYPTO SENTIMENT ANALYZER")
    print("=" * 60)
    print("  Updated: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("\n  BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")
    print("  Source: https://github.com/will-work-for-bitcoin/crypto-sentiment-analyzer")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--export":
        print(json.dumps({"status": "ok"}, indent=2))
    else:
        display()
