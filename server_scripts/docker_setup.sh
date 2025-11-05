#!/bin/bash

echo "Please make sure you are executing this script as your newly created primary user! Not root..."
echo "Also execute this script as a 'sudo' command for privs..."
sleep 1.0


echo "Creating new directory in APT '/etc' folder for GPG keys..."
mkdir -p /etc/apt/keyrings 

echo "Fetching Docker signing key for Ubuntu and importing with GNUPG:"

curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

echo "Manually configuring APT for use with Docker repository:"

echo \ 
    "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] \
    https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | \
    sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

echo "Now updating APT package lists with docker pkg lists, then installing Docker Compose and dependencies..."
apt-get update
apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

echo "Adding primary user '$USER' to docker group for rootless execution..."

usermod -aG docker zodin

echo "Docker Compose is now fully installed and ready for use on this server. Please initiate a full reboot before continuing..."

