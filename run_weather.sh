#!/bin/bash

# ===== ASCII Weather Project Runner =====

echo "==========================================="
echo " Starting ASCII Weather Application"
echo "==========================================="

# Ask API key from user (hidden input)
read -p "Enter your OpenWeather API key: " OPENWEATHER_API_KEY
export OPENWEATHER_API_KEY

# URL display
URL="http://localhost:8000"
echo ""
echo "=== ASCII Weather Server is Live! ==="
echo "Open in browser:"
echo "  $URL"
echo ""
echo "On the webpage:"
echo "  1️⃣ First select a State"
echo "  2️⃣ Then select a City"
echo "  3️⃣ Click 'Get Weather' to view ASCII weather"
echo ""

# Auto-open browser (Windows Git Bash)
start "" "$URL"

# Run the server
python main.py
