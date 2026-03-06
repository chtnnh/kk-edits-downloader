#!/bin/bash

echo "Installing dependencies..."
python -m venv .venv
source ./.venv/bin/activate
pip install -r requirements.txt

echo "Running script..."
python main.py

echo "Done!"
