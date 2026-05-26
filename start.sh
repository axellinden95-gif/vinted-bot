#!/bin/bash

# ====================== CONFIG ======================
cd "$(dirname "$0")"

# Active l'environnement
source venv/bin/activate

# Fix SSL sur Mac (important pour les clients)
export SSL_CERT_FILE=$(python -m certifi)

echo "✅ Environnement activé + SSL fixé"

# Lance le bot
python3 bot.py