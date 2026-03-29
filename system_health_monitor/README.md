# Automated System Health Monitor (Python)

## Project Description

This Python script provides a comprehensive overview of a system's health, including operating system details, CPU usage, memory utilization, disk information, and network configuration. It's designed to help IT support professionals quickly assess the status of a machine, identify potential bottlenecks, and troubleshoot issues.

## Features

*   **System Information:** Displays OS type, node name, release, version, machine architecture, and processor details.
*   **Boot Time:** Shows when the system was last booted.
*   **CPU Information:** Provides physical and logical core counts, along with current CPU utilization percentage.
*   **Memory Information:** Details total, available, used memory, and usage percentage.
*   **Disk Information:** Lists all disk partitions, their mount points, file system types, total size, used space, free space, and usage percentage.
*   **Network Information:** Shows IP and MAC addresses for all network interfaces.

## Technologies Used

*   **Python 3:** The core programming language.
*   **`psutil` library:** A cross-platform library for retrieving information on running processes and system utilization (CPU, memory, disks, network, sensors).
*   **`platform` module:** Used for retrieving system information.
*   **`datetime` module:** Used for handling boot time information.

## How to Run

1.  **Install `psutil`:**
    ```bash
    pip install psutil
    ```
2.  **Navigate to the project directory:**
    ```bash
    cd /home/ubuntu/it_portfolio/system_health_monitor
    ```
3.  **Execute the script:**
    ```bash
    python monitor.py
    ```

## What This Project Demonstrates

This project showcases the ability to:

*   **Automate System Monitoring:** Develop scripts to gather critical system health data programmatically.
*   **Utilize Python for IT Operations:** Apply Python scripting skills to practical IT support tasks.
*   **Understand System Internals:** Demonstrate knowledge of operating system components, resource management (CPU, memory, disk), and networking basics.
*   **Troubleshooting Foundation:** Provide a foundational tool for initial system diagnostics and performance analysis.
*   **Problem-Solving:** Implement a solution to a common IT need (system health checks).

## Future Enhancements

*   Add logging capabilities to store historical data.
*   Implement alert mechanisms for critical thresholds (e.g., low disk space, high CPU usage).
*   Develop a graphical user interface (GUI) for easier interaction.
*   Integrate with cloud monitoring services.
