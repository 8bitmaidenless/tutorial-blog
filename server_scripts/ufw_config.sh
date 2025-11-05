#!/bin/bash

echo "Execute script with 'sudo' command."
sleep 0.5
echo "Please execute this setup script only after you've installed and confirmed that Docker Compose is ready..."
sleep 1.0

echo "Configuring UFW firewall rules, then enabling firewall."
sleep 0.5

echo "Adding rule: Allow all OpenSSH traffic."
ufw allow OpenSSH
sleep 0.2

echo "Adding rule: Allow TCP traffic for port 80"
ufw allow 80/tcp
sleep 0.2

echo "Adding rule: Allow TCP traffic over port 443"
ufw allow 443/tcp
sleep 0.2

echo "Firewall rules configured, enabling UFW service then starting up.."
sleep 0.5
ufw enable -y

ufw status

echo "UFW Setup scrip complete. Exiting."
