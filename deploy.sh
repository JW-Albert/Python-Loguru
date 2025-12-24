#!/bin/bash

set -e

echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
clear

echo "Running application..."
python src/main.py