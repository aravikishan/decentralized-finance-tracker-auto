#!/bin/bash
set -e
echo "Starting Decentralized Finance Tracker..."
uvicorn app:app --host 0.0.0.0 --port 9118 --workers 1
