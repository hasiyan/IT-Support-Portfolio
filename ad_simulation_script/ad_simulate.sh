#!/bin/bash

# This script simulates basic Active Directory user and group management operations.
# It does NOT interact with a real Active Directory instance.

LOG_FILE="ad_simulation.log"

echo "--- Active Directory Simulation Script Started ---" | tee -a $LOG_FILE
echo "Timestamp: $(date)" | tee -a $LOG_FILE
echo "" | tee -a $LOG_FILE

# Function to simulate adding a user
add_user() {
    local username=$1
    echo "Simulating: Adding user '$username'" | tee -a $LOG_FILE
    echo "User '$username' added successfully." | tee -a $LOG_FILE
}

# Function to simulate adding a group
add_group() {
    local groupname=$1
    echo "Simulating: Adding group '$groupname'" | tee -a $LOG_FILE
    echo "Group '$groupname' created successfully." | tee -a $LOG_FILE
}

# Function to simulate adding a user to a group
add_user_to_group() {
    local username=$1
    local groupname=$2
    echo "Simulating: Adding user '$username' to group '$groupname'" | tee -a $LOG_FILE
    echo "User '$username' added to group '$groupname' successfully." | tee -a $LOG_FILE
}

# Function to simulate disabling a user account
disable_user() {
    local username=$1
    echo "Simulating: Disabling user account '$username'" | tee -a $LOG_FILE
    echo "User '$username' account disabled." | tee -a $LOG_FILE
}

# --- Simulation Steps ---

echo "--- Creating Users --- " | tee -a $LOG_FILE
add_user "john.doe"
add_user "jane.smith"
add_user "peter.jones"
echo "" | tee -a $LOG_FILE

echo "--- Creating Groups --- " | tee -a $LOG_FILE
add_group "IT_Support"
add_group "Sales_Team"
add_group "HR_Department"
echo "" | tee -a $LOG_FILE

echo "--- Assigning Users to Groups --- " | tee -a $LOG_FILE
add_user_to_group "john.doe" "IT_Support"
add_user_to_group "jane.smith" "Sales_Team"
add_user_to_group "peter.jones" "HR_Department"
add_user_to_group "john.doe" "Sales_Team" # John is also in Sales for cross-functional tasks
echo "" | tee -a $LOG_FILE

echo "--- Disabling a User Account --- " | tee -a $LOG_FILE
disable_user "peter.jones" # Peter leaves the company
echo "" | tee -a $LOG_FILE

echo "--- Active Directory Simulation Script Finished ---" | tee -a $LOG_FILE
