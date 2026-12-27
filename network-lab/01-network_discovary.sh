#!/bin/bash

echo "================================"
echo " SENTINELAI NETWORK DISCOVERY"
echo "================================"

echo ""
echo "[1] NETWORK INTERFACES"

ip -br link

echo ""
echo "[2] IP ADDRESSES"

ip -br addr

echo ""
echo "[3] ROUTING TABLE"

ip route

echo ""
echo "[4] NETWORK NEIGHBOURS"

ip neigh 

echo ""
echo "[5] INTERFACE STATISTICS"
ip -s link

echo ""
echo "================================"
echo " DISCOVERY COMPLETED"
echo "================================"