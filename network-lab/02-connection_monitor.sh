#!/bin/bash

while true
do
    clear

    echo "================================"
    echo " SENTINELAI CONNECTION MONITOR"
    echo "================================"

    echo ""
    echo "[1] LISTENING PORTS"

    ss -tuln      # tcp,udp,listing,no of ports

    echo ""
    echo "[2] ESTABLISHED CONNECTIONS"

    ss -tn state established

    echo ""
    echo "[3] SOCKET SUMMARY"

    ss -s

    sleep 2

done