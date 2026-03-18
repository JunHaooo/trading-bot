# Roostoo Trading Bot

## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Add API keys in config.py

3. Run bot:
python main.py

## Strategy
Pair trading BTC/ETH using ratio deviation.

## Deployment (AWS EC2)

1. Launch EC2 (Ubuntu)
2. SSH into instance
3. Install Python:
   sudo apt update
   sudo apt install python3-pip
4. Upload files
5. Run:
   python3 main.py