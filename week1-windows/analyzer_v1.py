import csv

failed = {}

with open("practice_windows_security_log.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["event_id"] == "4625":
            ip = row["source_ip"]
            failed[ip] = failed.get(ip, 0) + 1

print("Failed logins per IP:", failed)

top_ip = max(failed, key=failed.get)
print("Top attacker IP:", top_ip, "with", failed[top_ip], "failures")

for ip, count in failed.items():
    if count > 10:
        print("ALERT: possible brute force from", ip, "-", count, "failures")