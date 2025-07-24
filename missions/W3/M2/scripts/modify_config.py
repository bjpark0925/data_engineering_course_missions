#!/usr/bin/env python3
import os
import argparse
import shutil
import xml.etree.ElementTree as ET
import subprocess

# 설정할 값들
CONFIG_UPDATES = {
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

def backup_file(path):
    backup_path = path + ".bak"
    if not os.path.exists(backup_path):
        shutil.copy2(path, backup_path)
        print(f"✔ Backed up {path} → {backup_path}")
    else:
        print(f"✔ Backup already exists for {path}")

def modify_xml_file(file_path, updates):
    try:
        tree = ET.parse(file_path)
    except ET.ParseError as e:
        print(f"❌ Failed to parse {file_path}: {e}")
        return
    except Exception as e:
        print(f"❌ Unexpected error reading {file_path}: {e}")
        return

    root = tree.getroot()
    if root.tag != "configuration":
        print(f"⚠ Skipping invalid config file: {file_path}")
        return

    updated = False
    for prop, val in updates.items():
        found = False
        for prop_elem in root.findall("property"):
            name = prop_elem.find("name")
            if name is not None and name.text == prop:
                value = prop_elem.find("value")
                if value is not None and value.text != val:
                    print(f"  → {prop} updated: {value.text} → {val}")
                    value.text = val
                    updated = True
                found = True
                break

        if not found:
            new_prop = ET.SubElement(root, "property")
            ET.SubElement(new_prop, "name").text = prop
            ET.SubElement(new_prop, "value").text = val
            print(f"  → {prop} added with value: {val}")
            updated = True

    if updated:
        try:
            tree.write(file_path)
            print(f"✔ Modified {os.path.basename(file_path)}")
        except Exception as e:
            print(f"❌ Failed to write {file_path}: {e}")
    else:
        print(f"✔ No changes needed for {os.path.basename(file_path)}")

def restart_hadoop_services():
    script_path = os.path.join(os.path.dirname(__file__), "restart_hadoop_services.sh")
    if os.path.exists(script_path):
        print("🔁 Restarting Hadoop services...")
        try:
            subprocess.run(["bash", script_path], check=True)
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to restart Hadoop services: {e}")
    else:
        print("⚠ restart_hadoop_services.sh not found. Skipping service restart.")

def main():
    parser = argparse.ArgumentParser(description="Modify Hadoop config files.")
    parser.add_argument(
        "--config-dirs",
        nargs="+",
        required=True,
        help="List of directories containing the config XML files (e.g., master worker)",
    )
    args = parser.parse_args()

    for config_dir in args.config_dirs:
        print(f"\n📂 Processing directory: {config_dir}")
        for file_name, update_dict in CONFIG_UPDATES.items():
            file_path = os.path.join(config_dir, file_name)
            if os.path.exists(file_path):
                backup_file(file_path)
                modify_xml_file(file_path, update_dict)
            else:
                print(f"⚠ File not found: {file_path}")

    restart_hadoop_services()
    print("\n✅ All modifications completed.\n")

if __name__ == "__main__":
    main()
