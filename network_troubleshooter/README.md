# Network Connectivity Troubleshooter (Python)

## Project Description

This Python script is a command-line tool designed to help IT support professionals diagnose common network connectivity issues. It performs DNS resolution checks, ping tests, and port connectivity checks for specified services (HTTP, HTTPS, SSH, RDP) to a target host. This tool is invaluable for quickly identifying whether a server is reachable, its domain name resolves correctly, and if essential services are listening on their respective ports.

## Features

*   **DNS Resolution Check:** Verifies if a given hostname can be resolved to an IP address.
*   **Ping Test:** Checks the reachability of a host using ICMP (ping).
*   **Port Connectivity Check:** Attempts to connect to common service ports (80, 443, 22, 3389) on the target host to determine if they are open and listening.
*   **User-Friendly Interface:** Prompts the user for a target hostname or IP address.

## Technologies Used

*   **Python 3:** The core programming language.
*   **`socket` module:** Used for network connections, DNS resolution, and port checking.
*   **`subprocess` module:** Used to execute system commands like `ping`.
*   **`sys` module:** Used to detect the operating system for platform-specific commands.

## How to Run

1.  **Navigate to the project directory:**
    ```bash
    cd /home/ubuntu/it_portfolio/network_troubleshooter
    ```
2.  **Execute the script:**
    ```bash
    python network_troubleshooter.py
    ```
3.  **Follow the prompts:** The script will ask you to enter a target hostname or IP address.

## What This Project Demonstrates

This project showcases the ability to:

*   **Diagnose Network Issues:** Apply fundamental networking concepts (DNS, ICMP, TCP ports) to troubleshoot connectivity problems.
*   **Utilize Python for Network Diagnostics:** Develop practical tools for IT support using Python scripting.
*   **Understand Network Protocols:** Demonstrate knowledge of how DNS, ping, and TCP connections work.
*   **Problem-Solving:** Implement a systematic approach to identify the root cause of network communication failures.
*   **Automation in IT:** Create automated scripts to streamline diagnostic processes.

## Future Enhancements

*   Add support for more network protocols (e.g., traceroute, telnet simulation).
*   Implement a graphical user interface (GUI).
*   Allow for batch processing of multiple hosts or ports.
*   Integrate with logging and reporting mechanisms.
*   Add advanced error handling and more detailed diagnostic messages.
