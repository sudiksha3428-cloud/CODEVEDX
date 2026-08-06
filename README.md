# Vulnerability Scanning and Assessment

## Project Overview

This project is a Python-based Vulnerability Scanning and Assessment tool that uses the Nmap library to scan a target system, identify open ports and running services, assess potential security risks, and generate a CSV report containing the scan results and recommendations.

The project is intended for educational purposes and helps users understand the basics of network security and vulnerability assessment.

---

## Objectives

- Scan a target IP address.
- Detect open TCP ports.
- Identify running services.
- Assess the risk level of discovered services.
- Provide basic security recommendations.
- Export scan results to a CSV report.

---

## Technologies Used

- Python 3
- Nmap
- python-nmap
- CSV Module
- datetime Module
- Visual Studio Code

---

## Project Structure

```
Vulnerability-Scanning/
│
├── main.py
├── scan_report.csv
└── README.md
```

---

## Installation

### Install Python

Download and install Python from:

https://www.python.org/downloads/

### Install Nmap

Download and install Nmap:

https://nmap.org/download.html

### Install Python Package

```bash
pip install python-nmap
```

---

## How to Run

Open the project folder in Visual Studio Code.

Run:

```bash
python main.py
```

Enter the target IP address:

```
127.0.0.1
```

Example Output:

```
Scanning 127.0.0.1...

Host: 127.0.0.1
State: up

Protocol: tcp

Port: 135
State: open
Service: msrpc
Risk: Medium
Recommendation: Restrict RPC access.

--------------------------------

Port: 445
State: open
Service: microsoft-ds
Risk: High
Recommendation: Disable SMBv1 and secure SMB.

Scan completed successfully.
Report saved as scan_report.csv
```

---

## CSV Report

The program automatically generates:

```
scan_report.csv
```

Example:

| Date | Target | Port | Service | State | Risk | Recommendation |
|------|--------|------|---------|-------|------|----------------|
|2026-08-05|127.0.0.1|135|msrpc|open|Medium|Restrict RPC access|
|2026-08-05|127.0.0.1|445|microsoft-ds|open|High|Disable SMBv1 and secure SMB|

---

## Features

- Scans target IP addresses.
- Detects open ports.
- Identifies running services.
- Assigns risk levels.
- Provides security recommendations.
- Generates CSV reports.
- Easy to use and lightweight.

---

## Limitations

- Performs basic port-based assessment only.
- Does not detect advanced vulnerabilities (CVEs).
- Requires Nmap to be installed.
- Intended for educational and authorized testing only.

---

## Future Enhancements

- GUI using Tkinter.
- PDF report generation.
- HTML report generation.
- Automatic CVE lookup.
- Network range scanning.
- Vulnerability severity visualization.
- Email report generation.

---

## Ethical Use

This project is designed strictly for educational purposes and authorized security assessments. Users must obtain proper permission before scanning any network or system they do not own.

---

## Author

**Sudiksha**

Cybersecurity task-1
