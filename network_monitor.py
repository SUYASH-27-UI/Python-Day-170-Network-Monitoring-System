import subprocess
import platform
import csv
from datetime import datetime

DEVICES = {
    "Router": "192.168.1.1",
    "Google DNS": "8.8.8.8",
    "Cloudflare DNS": "1.1.1.1"
}

def check_device(ip):
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "2000", ip]
    else:
        command = ["ping", "-c", "1", "-W", "2", ip]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=4
        )

        return result.returncode == 0

    except (subprocess.TimeoutExpired, OSError):
        return False


def monitor_devices():
    results = []

    print("\n===== NETWORK MONITOR =====")

    for name, ip in DEVICES.items():
        online = check_device(ip)

        status = "ONLINE" if online else "OFFLINE"

        print(f"{name} ({ip}) : {status}")

        results.append([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            name,
            ip,
            status
        ])

    return results


def save_report(results):
    filename = "network_report.csv"

    try:
        with open(filename, "a", newline="") as file:
            writer = csv.writer(file)

            if file.tell() == 0:
                writer.writerow([
                    "Timestamp", "Device", "IP", "Status"
                ])

            writer.writerows(results)

        print("\nReport saved successfully!")

    except OSError as error:
        print("Could not save report:", error)


def main():
    while True:
        print("\n1. Check Devices")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            results = monitor_devices()
            save_report(results)

        elif choice == "2":
            print("Monitoring stopped.")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
