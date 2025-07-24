#!/bin/bash

echo "🔁 Restarting Hadoop services..."

# Define all hosts
HDFS_NAMENODES=("master")
HDFS_DATANODES=("worker1" "worker2" "worker3")
HDFS_SECONDARYNAMENODES=("master")
YARN_RESOURCEMANAGERS=("master")
YARN_NODEMANAGERS=("worker1" "worker2" "worker3")

# Stop HDFS
echo "Stopping Hadoop DFS..."
for host in "${HDFS_NAMENODES[@]}"; do
    ssh "$host" stop-dfs.sh
done

# Stop SecondaryNamenode
for host in "${HDFS_SECONDARYNAMENODES[@]}"; do
    ssh "$host" stop-secure-dns.sh 2>/dev/null
done

# Stop YARN
echo "Stopping YARN..."
for host in "${YARN_NODEMANAGERS[@]}"; do
    ssh "$host" stop-yarn.sh
done

# Start HDFS
echo "Starting Hadoop DFS..."
for host in "${HDFS_NAMENODES[@]}"; do
    ssh "$host" start-dfs.sh
done

# Start SecondaryNamenode
for host in "${HDFS_SECONDARYNAMENENODES[@]}"; do
    ssh "$host" start-secure-dns.sh 2>/dev/null
done

# Start YARN
echo "Starting YARN..."
for host in "${YARN_RESOURCEMANAGERS[@]}"; do
    ssh "$host" start-yarn.sh
done

echo "✅ Hadoop services restarted successfully."

