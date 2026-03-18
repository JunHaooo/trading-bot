#!/bin/bash

echo "Starting bot..."

while true
do
    python3 main.py
    echo "Restarting bot in 5 seconds..."
    sleep 5
done