#!/usr/bin/env python3
import subprocess
import os

# 확인할 설정 키와 기대값
CONF_CHECKS = [
    ("hdfs", "fs.defaultFS", "hdfs://namenode:9000"),
    ("hdfs", "hadoop.tmp.dir", "/hadoop/tmp"),
    ("hdfs", "io.file.buffer.size", "131072"),
    ("hdfs", "dfs.replication", "2"),
    ("hdfs", "dfs.blocksize", "134217728"),
    ("hdfs", "dfs.namenode.name.dir", "/hadoop/dfs/name"),
    ("hadoop", "mapreduce.framework.name", "yarn"),
    ("hadoop", "mapreduce.task.io.sort.mb", "256"),
    ("yarn", "yarn.resourcemanager.address", "namenode:8032"),
    ("yarn", "yarn.nodemanager.resource.memory-mb", "8192"),
    ("yarn", "yarn.scheduler.minimum-allocation-mb", "1024"),
]

def run_getconf_checks():
    for tool, key, expected in CONF_CHECKS:
        cmd = [tool, "getconf", "-confKey", key]
        try:
            result = subprocess.check_output(cmd, stderr=subprocess.DEVNULL).decode().strip()
            if result == expected:
                print(f"PASS: {cmd} -> {result}")
            else:
                print(f"FAIL: {cmd} -> {result} (expected {expected})")
        except Exception as e:
            print(f"ERROR: Failed to run {' '.join(cmd)}: {e}")

def check_replication_factor():
    local_file = "/tmp/hdfs_test_file.txt"
    hdfs_file = "/tmp/hdfs_test_file.txt"

    # Create a local test file
    with open(local_file, "w") as f:
        f.write("hello hadoop\nhello world\n")

    try:
        subprocess.run(["hdfs", "dfs", "-rm", "-f", hdfs_file], stdout=subprocess.DEVNULL)
        subprocess.run(["hdfs", "dfs", "-put", local_file, hdfs_file], check=True)
        output = subprocess.check_output(["hdfs", "fsck", hdfs_file, "-files", "-blocks", "-locations"]).decode()

        if "replicas=2" in output:
            print("PASS: Replication factor is 2")
        else:
            print("FAIL: Replication factor is not 2")
    except Exception as e:
        print(f"ERROR: Replication factor check failed: {e}")

def run_mapreduce_job():
    input_path = "/tmp/hdfs_test_file.txt"
    output_path = "/tmp/hdfs_output"

    try:
        subprocess.run(["hdfs", "dfs", "-rm", "-r", "-f", output_path], stdout=subprocess.DEVNULL)

        result = subprocess.run([
            "hadoop", "jar",
            "/opt/hadoop/share/hadoop/mapreduce/hadoop-mapreduce-examples-*.jar",
            "wordcount", input_path, output_path
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

        if result.returncode == 0:
            print("PASS: MapReduce job completed successfully")
        else:
            print("FAIL: MapReduce job failed")
    except Exception as e:
        print(f"ERROR: MapReduce job execution failed: {e}")

def check_yarn_memory():
    try:
        result = subprocess.check_output(["yarn", "node", "-list"]).decode()
        lines = result.splitlines()
        for line in lines:
            if "Total Memory" in line:
                mem = int(line.strip().split(":")[-1].strip().replace("MB", ""))
                if mem >= 8192:
                    print("PASS: YARN total memory >= 8192 MB")
                else:
                    print(f"FAIL: YARN total memory too low: {mem} MB")
                return
        print("FAIL: Could not find YARN total memory info")
    except Exception as e:
        print(f"ERROR: YARN memory check failed: {e}")

def main():
    print("🔍 Running Hadoop Configuration Verification\n")
    run_getconf_checks()
    check_replication_factor()
    run_mapreduce_job()
    check_yarn_memory()
    print("\n🎉 Verification complete.")

if __name__ == "__main__":
    main()
