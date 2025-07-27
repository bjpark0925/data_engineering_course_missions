#!/usr/bin/env python3
"""
verify_config.py - Hadoop 설정 파일들의 핵심 값이 올바르게 설정되었는지 확인

• core-site.xml, hdfs-site.xml, mapred-site.xml, yarn-site.xml 내 주요 key-value를 검증
• 예상값과 실제값을 비교하여 PASS/FAIL 출력
"""

import xml.etree.ElementTree as ET
import os

# 설정 파일 경로
HADOOP_CONF_DIR = "/opt/hadoop/etc/hadoop"

FILES = {
    "core-site.xml": {
        "fs.defaultFS": "hdfs://namenode:9000",
        "hadoop.tmp.dir": "/hadoop/tmp"
    },
    "hdfs-site.xml": {
        "dfs.replication": "2",
        "dfs.blocksize": "134217728",
        "dfs.namenode.name.dir": "/hadoop/dfs/name"
    },
    "mapred-site.xml": {
        "mapreduce.framework.name": "yarn",
        "mapreduce.jobhistory.address": "namenode:10020",
        "mapreduce.task.io.sort.mb": "256"
    },
    "yarn-site.xml": {
        "yarn.resourcemanager.address": "namenode:8032",
        "yarn.nodemanager.resource.memory-mb": "8192",
        "yarn.scheduler.minimum-allocation-mb": "1024"
    }
}

def parse_config(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
        return {p.find("name").text: p.find("value").text for p in root.findall("property")}
    except Exception as e:
        print(f"❌ Error parsing {file_path}: {e}")
        return {}

def check_config(filename, expected_kv):
    filepath = os.path.join(HADOOP_CONF_DIR, filename)
    actual_kv = parse_config(filepath)
    for key, expected_value in expected_kv.items():
        actual_value = actual_kv.get(key)
        if actual_value == expected_value:
            print(f"✅ PASS: {filename}: {key} = {actual_value}")
        else:
            print(f"❌ FAIL: {filename}: {key} = {actual_value} (expected: {expected_value})")

def main():
    for filename, kv in FILES.items():
        check_config(filename, kv)

if __name__ == "__main__":
    main()
