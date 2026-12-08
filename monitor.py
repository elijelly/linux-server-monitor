
import psutil
import platform
import datetime
import logging
import time
import argparse

logging.basicConfig(
    filename="system_monitor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def monitor_system():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    print("\nLINUX SERVER MONITOR")
    print("-" * 35)
    print("Hostname:", platform.node())
    print("Time:", datetime.datetime.now())
    print("CPU Usage:", cpu, "%")
    print("Memory Usage:", memory.percent, "%")
    print("Disk Usage:", disk.percent, "%")

    logging.info(
        f"CPU: {cpu}% | Memory: {memory.percent}% | Disk: {disk.percent}%"
    )

    if cpu > 80:
        logging.warning("High CPU usage detected!")

    if memory.percent > 80:
        logging.warning("High memory usage detected!")

    if disk.percent > 80:
        logging.warning("Low disk space detected!")


def main():
    parser = argparse.ArgumentParser(
        description="Linux Server Monitoring Application"
    )

    parser.add_argument(
        "--continuous",
        action="store_true",
        help="Run continuous monitoring every 10 seconds"
    )

    args = parser.parse_args()

    if args.continuous:
        print("Starting Linux Server Monitor...")
        print("Monitoring every 10 seconds.")
        print("Press CTRL+C to stop.\n")

        try:
            while True:
                monitor_system()
                time.sleep(10)

        except KeyboardInterrupt:
            print("\nMonitoring stopped.")
            logging.info("Monitoring stopped by user.")

    else:
        print("Running single monitoring check...")
        monitor_system()
        print("\nMonitoring check completed.")


if __name__ == "__main__":
    main()
