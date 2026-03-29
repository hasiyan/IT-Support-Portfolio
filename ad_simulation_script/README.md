# Active Directory Simulation Script (Bash)

## Project Description

This Bash script simulates fundamental Active Directory (AD) user and group management operations. It's designed to demonstrate an understanding of common tasks performed by IT support professionals and system administrators in an AD environment, such as creating users, creating groups, adding users to groups, and disabling user accounts. 

**Note:** This script is a simulation and does not interact with a live Active Directory instance. It outputs the simulated actions to the console and a log file.

## Features

*   **User Creation:** Simulates the creation of new user accounts.
*   **Group Creation:** Simulates the creation of security groups.
*   **Group Membership Management:** Simulates adding users to specific groups.
*   **User Account Management:** Simulates disabling user accounts.
*   **Logging:** All simulated actions are logged to `ad_simulation.log`.

## Technologies Used

*   **Bash Scripting:** The core language for automation in Linux/Unix environments.
*   **`tee` command:** Used for displaying output to the console and simultaneously writing it to a log file.

## How to Run

1.  **Navigate to the project directory:**
    ```bash
    cd /home/ubuntu/it_portfolio/ad_simulation_script
    ```
2.  **Make the script executable:**
    ```bash
    chmod +x ad_simulate.sh
    ```
3.  **Execute the script:**
    ```bash
    ./ad_simulate.sh
    ```

## What This Project Demonstrates

This project showcases the ability to:

*   **Automate Administrative Tasks:** Develop scripts to automate routine user and group management, a critical skill for IT support.
*   **Understand Active Directory Concepts:** Demonstrate familiarity with core AD operations and their importance in enterprise environments.
*   **Apply Scripting for IT Operations:** Utilize Bash scripting for practical system administration tasks.
*   **Logging and Auditing:** Implement basic logging for tracking administrative actions.
*   **Problem-Solving:** Create a simulated environment to practice and understand AD management without requiring a live AD setup.

## Future Enhancements

*   Expand simulation to include more AD operations (e.g., password resets, organizational unit management).
*   Integrate with a simple database to persist simulated user and group data.
*   Develop a Python-based version for more complex logic and potential integration with LDAP libraries for actual AD interaction (in a controlled environment).
