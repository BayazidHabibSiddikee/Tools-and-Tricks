import nmap
import socket
import time

def scan_subnet(subnet):
    print(f"Scanning subnet {subnet} for live hosts...")
    live_hosts = []

    for i in range(1, 255):
        ip = f"{subnet}.{i}"
        try:
            socket.gethostbyaddr(ip)
            live_hosts.append(ip)
        except socket.herror:
            continue

    return live_hosts

def scan_ports(ip, ports="20-1000"):
    print(f"\nScanning {ip} on ports {ports}...")
    nm = nmap.PortScanner()
    nm.scan(ip, ports)

    if ip in nm.all_hosts():
        for proto in nm[ip].all_protocols():
            ports_list = nm[ip][proto].keys()
            for port in sorted(ports_list):
                state = nm[ip][proto][port]['state']
                name = nm[ip][proto][port]['name']
                print(f"  Port {port}/{proto} is {state} ({name})")

if __name__ == "__main__":
    subnet = input("Enter subnet (e.g. 192.168.1): ")
    start_time = time.time()

    live_hosts = scan_subnet(subnet)

    if live_hosts:
        print("\nLive hosts found:")
        for host in live_hosts:
            print(f" - {host}")

        for host in live_hosts:
            scan_ports(host)
    else:
        print("No live hosts found.")

    print(f"\nScan completed in {round(time.time() - start_time, 2)} seconds.")
