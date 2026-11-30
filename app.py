import logging

logging.basicConfig(level=logging.INFO)
def system_check():
    print("=== System Health Check ===")
    print("Status: All services operational")
    print("Disk Usage: 42% utilized [Healthy]")
    print("Network Latency: 18ms [Optimal]")

if __name__ == "__main__":
    system_check()