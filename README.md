# Lab 1 - Multi-step API automation

Python script that automates a three-step API workflow and retrieves the final flag:
1. `POST /api/token` - fetch a short-lived token
2. `POST /api/verify` - verify it within the deadline (Bearer token) to get a secret
3. `POST /api/flag` - exchange token + secret for the flag before the claim window closes

## Requirements

- Python 3 with `venv`
- Network access to the lab API at `http://10.3.10.104:3000` (Tailscale network must be connected - the API is only reachable from inside the Tailscale network)

## Installation

    git clone https://github.com/Farbod-Nourzad/api-flow-automation.git
    cd api-flow-automation
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Run

    python solve.py

Exit code 0 = flag retrieved, exit code 1 = any step failed.
