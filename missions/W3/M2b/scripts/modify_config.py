import os
import sys
import shutil
import xml.etree.ElementTree as ET

# 각 설정 파일에 적용할 key-value 쌍 정의
CONFIG_CHANGES = {
    "core-site.xml": {
        "fs.defaultFS": "hdfs://namenode:9000",
        "hadoop.tmp.dir": "/hadoop/tmp",
        "io.file.buffer.size": "131072",
    },
    "hdfs-site.xml": {
        "dfs.replication": "2",
        "dfs.blocksize": "134217728",
        "dfs.namenode.name.dir": "/hadoop/dfs/name",
    },
    "mapred-site.xml": {
        "mapreduce.framework.name": "yarn",
        "mapreduce.jobhistory.address": "namenode:10020",
        "mapreduce.task.io.sort.mb": "256",
    },
    "yarn-site.xml": {
        "yarn.resourcemanager.address": "namenode:8032",
        "yarn.nodemanager.resource.memory-mb": "8192",
        "yarn.scheduler.minimum-allocation-mb": "1024",
    },
}

def modify_xml_file(filepath, changes):
    """
    XML 파일을 파싱하고, 지정된 설정 키에 해당하는 값을 수정하거나 추가
    수정 전 백업을 수행
    """
    # 기존 파일 백업 (.bak 확장자로 저장)
    backup_path = filepath + ".bak"
    shutil.copyfile(filepath, backup_path)
    print(f"[+] Backed up: {filepath} → {backup_path}")

    # XML 파싱 시작
    tree = ET.parse(filepath)
    root = tree.getroot()

    # 설정 항목 순회
    for name, new_value in changes.items():
        found = False

        # 기존 property 블록을 순회하면서 키가 존재하는지 확인
        for prop in root.findall("property"):
            name_element = prop.find("name")
            value_element = prop.find("value")

            if name_element is not None and name_element.text == name:
                # 키가 이미 존재하면 값만 변경
                value_element.text = new_value
                found = True
                break

        if not found:
            # 키가 존재하지 않으면 새 property 블록 추가
            new_prop = ET.SubElement(root, "property")
            ET.SubElement(new_prop, "name").text = name
            ET.SubElement(new_prop, "value").text = new_value

    # 변경된 XML 파일 저장
    tree.write(filepath)
    print(f"[✓] Modified: {os.path.basename(filepath)}")

def main(config_dir):
    """
    설정 디렉토리 내 XML 파일을 순회하면서 수정 수행
    """
    # 디렉토리 유효성 검사
    if not os.path.isdir(config_dir):
        print(f"[!] Error: '{config_dir}' is not a valid directory.")
        sys.exit(1)

    # 각 XML 파일에 대해 설정 변경 적용
    for filename, changes in CONFIG_CHANGES.items():
        filepath = os.path.join(config_dir, filename)

        if os.path.isfile(filepath):
            modify_xml_file(filepath, changes)
        else:
            print(f"[!] Warning: {filename} not found in {config_dir}")

if __name__ == "__main__":
    # 인자 수 확인
    if len(sys.argv) != 2:
        print("Usage: python3 modify_config.py <config_directory>")
        sys.exit(1)

    # 설정 디렉토리 경로 인자 받아 실행
    config_dir = sys.argv[1]
    main(config_dir)
