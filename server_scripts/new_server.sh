#!/bin/bash

echo "Doing first time package list fetch and first time package upgrade..."

apt-get update && apt-get upgrade -y 

apt-get install -y git curl vim ufw apt-transport-https ca-certificates gnupg lsb-release

echo "Installed core Ubuntu packages..."

echo "Adding primary user..."

adduser zodin

echo "Giving new user SUDO privileges..."

usermod -aG sudo zodin

