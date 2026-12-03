
import csv
from collections import Counter

# Name of our security log file
LOG_FILE = "login_logs.csv"

# Store failed login attempts
failed_by_ip = Counter()

total_events = 0
successful_logins = 0
failed_logins = 0

# Read the security log file
with open(LOG_FILE, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        total_events += 1

        status = row["status"].strip().upper()
        source_ip = row["source_ip"].strip()

        if status == "FAILED":
            failed_logins += 1
            failed_by_ip[source_ip] += 1

        elif status == "SUCCESS":
            successful_logins += 1

# Display security report
print("\n===== SOC SECURITY LOG REPORT =====")

print("Total Events:", total_events)
print("Successful Logins:", successful_logins)
print("Failed Logins:", failed_logins)

print("\n===== SECURITY ALERTS =====")

alert_found = False

for ip, attempts in failed_by_ip.items():

    if attempts >= 3:
        alert_found = True

        print("[ALERT] Repeated failed logins detected!")
        print("Source IP:", ip)
        print("Failed Attempts:", attempts)
        print("Action: Investigate this activity.")

if not alert_found:
    print("No repeated failed login patterns detected.")

print("\n===== ANALYSIS COMPLETED =====")
