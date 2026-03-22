import os
import socket
import requests
import time
import sys
from colorama import Fore, Style, init

# Initialization
init(autoreset=True)

# --- CONFIGURATION & COLORS ---
C = Fore.CYAN
G = Fore.GREEN
R = Fore.RED
Y = Fore.YELLOW
W = Fore.WHITE
M = Fore.MAGENTA
B = Style.BRIGHT

def clear():
    os.system('clear' if os.name == 'posix' else 'cls')

def animation(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)
    print()

def heavy_banner():
    clear()
    banner = f"""
{C}{B}╔════════════════════════════════════════════════════════════╗
{M}{B}   ███████╗███╗   ██╗██╗     ██╗████████╗███████╗
{M}{B}   ██╔════╝████╗  ██║██║     ██║╚══██╔══╝██╔════╝
{M}{B}   █████╗  ██╔██╗ ██║██║     ██║   ██║   █████╗  
{M}{B}   ██╔══╝  ██║╚██╗██║██║     ██║   ██║   ██╔══╝  
{M}{B}   ███████╗██║ ╚████║███████╗██║   ██║   ███████╗
{M}{B}   ╚══════╝╚═╝  ╚═══╝╚══════╝╚═╝   ╚═╝   ╚══════╝
{Y}{B}             ⚡ SNI INSPECTION ELITE PRO ⚡
{C}{B}╚════════════════════════════════════════════════════════════╝
{W}  [+] Status: {G}Online{W} | [+] Version: {G}3.5.0{W} | [+] OS: {G}Termux/Linux
{C}{B}══════════════════════════════════════════════════════════════
    """
    print(banner)

def get_server_info(sni):
    try:
        # Resolve IP
        ip = socket.gethostbyname(sni)
        
        # Detect CDN/Server via HTTP Headers
        cdn = "Unknown"
        headers_found = {}
        
        try:
            res = requests.get(f"http://{sni}", timeout=5, headers={'User-Agent': 'Mozilla/5.0'})
            server = res.headers.get('Server', '').lower()
            via = res.headers.get('Via', '').lower()
            x_amz = res.headers.get('x-amz-id-2', '')

            # Detailed Detection Logic
            if 'cloudflare' in server: cdn = "Cloudflare"
            elif 'cloudfront' in via or 'cloudfront' in server: cdn = "Cloudfront"
            elif 'nginx' in server: cdn = "Nginx"
            elif 'amazons3' in server or x_amz: cdn = "AmazonS3"
            elif 'aws' in server or 'awselb' in server: cdn = "AWS"
            else: cdn = server.capitalize() if server else "Private/No-Header"
        except:
            cdn = "Firewalled/No-Response"

        return ip, cdn

    except Exception:
        return None, None

def show_loading():
    chars = ["/", "-", "\\", "|"]
    for i in range(15):
        sys.stdout.write(f"\r{Y}[*] Scanning Infrastructure... {chars[i % len(chars)]}")
        sys.stdout.flush()
        time.sleep(0.1)
    print("\n")

def generate_dark_tunnel_payloads(sni):
    return {
        "WebSocket Premium": f"GET / HTTP/1.1[crlf]Host: {sni}[crlf]Upgrade: websocket[crlf]Connection: Upgrade[crlf][crlf]",
        "Enhanced Front-Domain": f"GET http://{sni}/ HTTP/1.1[crlf]Host: {sni}[crlf]X-Online-Host: {sni}[crlf]Connection: Keep-Alive[crlf][crlf]",
        "Turbo SSL Connect": f"CONNECT {sni}:443 HTTP/1.1[crlf]Host: {sni}[crlf]Proxy-Connection: Keep-Alive[crlf][crlf]",
        "Legacy Back-Inject": f"POST / HTTP/1.1[crlf]Host: {sni}[crlf]Content-Length: 0[crlf]Expect: 100-continue[crlf][crlf]"
    }

def process():
    heavy_banner()
    sni = input(f"{G}{B}[IN] Enter SNI Target: {W}").strip()
    
    if not sni:
        print(f"{R}[!] Error: SNI cannot be empty!")
        return

    show_loading()
    ip, cdn = get_server_info(sni)

    if not ip:
        print(f"{R}[✖] FAILED: Could not resolve hostname. Check your internet connection.")
        return

    # --- Filtering Logic ---
    is_tunable = True
    errors = []

    # IP Filter
    if ip.startswith(("23.", "29.", "184.")):
        is_tunable = False
        errors.append(f"Blocked IP Range Found: {ip}")

    # CDN Filter (Whitelist Only)
    allowed = ["Cloudflare", "Cloudfront", "Nginx", "Amazons3", "Aws"]
    if cdn not in allowed:
        is_tunable = False
        errors.append(f"Untunable Infrastructure: {cdn}")

    # --- Result Display ---
    print(f"{C}{B}┌─────────────── TARGET ANALYSIS ───────────────┐")
    print(f"{W}  Host: {Y}{sni}")
    print(f"{W}  IPv4: {Y}{ip}")
    print(f"{W}  CDN : {Y}{cdn}")
    print(f"{C}{B}└───────────────────────────────────────────────┘\n")

    if is_tunable:
        print(f"{G}{B}[✔] STATUS: TUNNABLE - PAYLOADS READY")
        print(f"{C}--------------------------------------------------")
        payloads = generate_dark_tunnel_payloads(sni)
        for name, pld in payloads.items():
            print(f"{M}{B}▶ {name}")
            print(f"{W}{pld}")
            print(f"{C}- - - - - - - - - - - - - - - - - - - - - - - - -")
    else:
        print(f"{R}{B}[✘] STATUS: NON-TUNNABLE")
        for err in errors:
            print(f"{R}    └─ {err}")
    
    print(f"\n{C}{B}══════════════════════════════════════════════════════════════")
    cont = input(f"{Y}[?] Scan another? (y/n): ").lower()
    if cont == 'y':
        process()
    else:
        print(f"{M}Exiting... Thank you for using Elite Pro.")
        sys.exit()

if __name__ == "__main__":
    try:
        process()
    except KeyboardInterrupt:
        print(f"\n{R}Aborted by user.")
