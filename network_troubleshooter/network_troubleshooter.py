import socket
import subprocess
import sys

def check_dns_resolution(hostname):
    try:
        ip_address = socket.gethostbyname(hostname)
        print(f"[DNS Check] {hostname} resolves to {ip_address}")
        return True
    except socket.gaierror:
        print(f"[DNS Check] Failed to resolve {hostname}")
        return False

def check_ping(hostname):
    try:
        # Use -c 4 for Linux/macOS, -n 4 for Windows
        param = '-c' if sys.platform != 'win32' else '-n'
        command = ['ping', param, '4', hostname]
        output = subprocess.run(command, capture_output=True, text=True, timeout=10)
        if output.returncode == 0:
            print(f"[Ping Check] {hostname} is reachable.\n{output.stdout.strip().splitlines()[-2]}") # Last line of summary
            return True
        else:
            print(f"[Ping Check] {hostname} is unreachable.\n{output.stderr.strip()}")
            return False
    except subprocess.TimeoutExpired:
        print(f"[Ping Check] Ping to {hostname} timed out.")
        return False
    except Exception as e:
        print(f"[Ping Check] An error occurred while pinging {hostname}: {e}")
        return False

def check_port_connectivity(hostname, port):
    try:
        with socket.create_connection((hostname, port), timeout=5):
            print(f"[Port Check] {hostname}:{port} is open.")
            return True
    except socket.timeout:
        print(f"[Port Check] Connection to {hostname}:{port} timed out.")
        return False
    except ConnectionRefusedError:
        print(f"[Port Check] Connection to {hostname}:{port} refused (port likely closed or firewall blocking).")
        return False
    except socket.gaierror:
        print(f"[Port Check] Failed to resolve {hostname}.")
        return False
    except Exception as e:
        print(f"[Port Check] An error occurred while checking {hostname}:{port}: {e}")
        return False

def main():
    print("--- Network Connectivity Troubleshooter ---")
    if len(sys.argv) > 1:
        target_host = sys.argv[1]
    else:
        target_host = "google.com" # Default to google.com if no argument is provided
    
    if not target_host:
        print("No target host provided. Exiting.")
        return

    print(f"\nTroubleshooting {target_host}...")

    # DNS Resolution Check
    print("\nPerforming DNS Resolution Check...")
    dns_ok = check_dns_resolution(target_host)

    # Ping Check
    print("\nPerforming Ping Check...")
    ping_ok = check_ping(target_host)

    # Common Port Checks (HTTP, HTTPS, SSH, RDP)
    print("\nPerforming Common Port Checks...")
    ports_to_check = {
        "HTTP": 80,
        "HTTPS": 443,
        "SSH": 22,
        "RDP": 3389
    }

    for service, port in ports_to_check.items():
        print(f"Checking {service} ({port})...")
        check_port_connectivity(target_host, port)

    print("\n--- Troubleshooting Complete ---")
    if dns_ok and ping_ok:
        print(f"Basic connectivity to {target_host} appears to be working.")
    else:
        print(f"Connectivity issues detected for {target_host}. Review the checks above.")

if __name__ == "__main__":
    main()
