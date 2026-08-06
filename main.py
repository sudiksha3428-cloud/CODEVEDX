import nmap
import csv
from datetime import datetime

scanner = nmap.PortScanner()

target = input("Enter IP address: ")

print(f"\nScanning {target}...\n")

scanner.scan(target, arguments="-F")

with open("scan_report.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Date",
        "Target",
        "Port",
        "Service",
        "State",
        "Risk",
        "Recommendation"
    ])

print("=" * 60)
print("         VULNERABILITY SCANNING REPORT")
print("=" * 60)

for host in scanner.all_hosts():

    print(f"\nHost: {host}")
    print(f"State: {scanner[host].state()}")

    for proto in scanner[host].all_protocols():

        print(f"\nProtocol: {proto}")
        print("-" * 60)

        ports = scanner[host][proto].keys()

        for port in sorted(ports):

            state = scanner[host][proto][port]["state"]
            service = scanner[host][proto][port]["name"]

            # Risk Assessment
            if service == "microsoft-ds":
                risk = "HIGH"
                recommendation = "Disable SMBv1, update Windows and restrict SMB access."

            elif service == "msrpc":
                risk = "MEDIUM"
                recommendation = "Restrict RPC access using Firewall."

            elif state == "open":
                risk = "LOW"
                recommendation = "Keep service updated."

            else:
                risk = "SAFE"
                recommendation = "No action required."

            print(f"Port           : {port}")
            print(f"Service        : {service}")
            print(f"State          : {state}")
            print(f"Risk Level     : {risk}")
            print(f"Recommendation : {recommendation}")
            print("-" * 60)

            with open("scan_report.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    target,
                    port,
                    service,
                    state,
                    risk,
                    recommendation
                ])

print("\nScan completed successfully.")
print("Report saved as scan_report.csv")