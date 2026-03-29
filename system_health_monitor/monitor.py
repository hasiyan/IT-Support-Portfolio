import psutil
import platform
import datetime
import time

def get_system_info():
    # OS Information
    uname = platform.uname()
    print(f"\n--- System Information ---")
    print(f"System: {uname.system}")
    print(f"Node Name: {uname.node}")
    print(f"Release: {uname.release}")
    print(f"Version: {uname.version}")
    print(f"Machine: {uname.machine}")
    print(f"Processor: {uname.processor}")

    # Boot Time
    boot_time_timestamp = psutil.boot_time()
    bt = datetime.datetime.fromtimestamp(boot_time_timestamp)
    print(f"Boot Time: {bt.year}/{bt.month}/{bt.day} {bt.hour}:{bt.minute}:{bt.second}")

def get_cpu_info():
    print(f"\n--- CPU Information ---")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    print(f"Current CPU Utilization: {psutil.cpu_percent(interval=1)}%")

def get_memory_info():
    print(f"\n--- Memory Information ---")
    svmem = psutil.virtual_memory()
    print(f"Total: {svmem.total / (1024**3):.2f} GB")
    print(f"Available: {svmem.available / (1024**3):.2f} GB")
    print(f"Used: {svmem.used / (1024**3):.2f} GB")
    print(f"Percentage: {svmem.percent}%")

def get_disk_info():
    print(f"\n--- Disk Information ---")
    partitions = psutil.disk_partitions()
    for partition in partitions:
        print(f"  Device: {partition.device}")
        print(f"  Mountpoint: {partition.mountpoint}")
        print(f"  File system type: {partition.fstype}")
        try:
            partition_usage = psutil.disk_usage(partition.mountpoint)
        except PermissionError:
            continue
        print(f"  Total Size: {partition_usage.total / (1024**3):.2f} GB")
        print(f"  Used: {partition_usage.used / (1024**3):.2f} GB")
        print(f"  Free: {partition_usage.free / (1024**3):.2f} GB")
        print(f"  Percentage: {partition_usage.percent}%")

def get_network_info():
    print(f"\n--- Network Information ---")
    if_addrs = psutil.net_if_addrs()
    for interface_name, interface_addresses in if_addrs.items():
        for address in interface_addresses:
            print(f"  Interface: {interface_name}")
            if str(address.family) == 'AddressFamily.AF_INET':
                print(f"    IP Address: {address.address}")
                print(f"    Netmask: {address.netmask}")
                print(f"    Broadcast IP: {address.broadcast}")
            elif str(address.family) == 'AddressFamily.AF_PACKET':
                print(f"    MAC Address: {address.address}")
                print(f"    Netmask: {address.netmask}")
                print(f"    Broadcast MAC: {address.broadcast}")

def main():
    print("Starting System Health Monitor...")
    get_system_info()
    get_cpu_info()
    get_memory_info()
    get_disk_info()
    get_network_info()
    print("\nSystem Health Monitor finished.")

if __name__ == "__main__":
    main()
