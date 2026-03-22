#!/data/data/com.termux/files/usr/bin/bash

# Colors for Termux
CYAN='\033[0;36m'
GREEN='\033[0;32m'
NC='\033[0m'

echo -e "${CYAN}[*] Installing Dependencies...${NC}"
pkg update && pkg upgrade -y
pkg install python -y

echo -e "${CYAN}[*] Installing Python Libraries...${NC}"
pip install -r requirements.txt

echo -e "${GREEN}[+] Setup Complete!${NC}"
echo -e "${GREEN}[+] Run the tool using: python SNI_ELITE_PRO.py${NC}"
