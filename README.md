# local_scanner
SCAN.PY
=======

A simple and focused network scanning utility designed for local network
enumeration. The tool discovers live hosts on a local network and performs
port, service, and vulnerability scans using Nmap.

This project is intended for educational use and authorized security testing
only.

--------------------------------------------------

FEATURES
--------
- Local network host discovery
- Fast and full port scanning
- Service and version detection
- Vulnerability scanning using Nmap NSE scripts
- Clean command-line interface
- Optional result saving to file

--------------------------------------------------

REQUIREMENTS
------------
- Linux system
- Python 3
- Nmap
- Scapy
- Root privileges

--------------------------------------------------

INSTALLATION
------------
Install required dependencies:

sudo apt install nmap python3-scapy -y

--------------------------------------------------

USAGE
-----
Run the script with sudo and provide a local network range in CIDR format.

sudo python3 scan.py <network> [options]

Example:
sudo python3 scan.py 192.168.1.0/24 --fast

--------------------------------------------------

OPTIONS
-------
--fast
    Scan common ports only (fast scan)

--full
    Scan all ports (1-65535)

--service
    Enable service and version detection

--vuln
    Run vulnerability detection scripts (Nmap NSE)

-h, --help
    Show help message

--------------------------------------------------

EXAMPLES
--------
Fast scan:
sudo python3 scan.py 192.168.1.0/24 --fast

Full scan with service detection:
sudo python3 scan.py 192.168.1.0/24 --full --service

Vulnerability scan:
sudo python3 scan.py 192.168.1.0/24 --vuln

--------------------------------------------------

OUTPUT
------
Results are displayed on screen after each scan.
You will be prompted to save the results to a file when the scan completes.

Saved files are created in the current directory with a timestamped name.

--------------------------------------------------

LIMITATIONS
-----------
- This tool works on local networks only
- Internet and public IP scanning is not supported
- Vulnerability scans may take longer to complete

--------------------------------------------------

DISCLAIMER
----------
This tool is intended for authorized testing and educational purposes only.
The author is not responsible for misuse or illegal use of this software.

--------------------------------------------------

AUTHOR
------
Patrick
