\# Day 3 - Python log analyzer v1



\## What I built

A Python script that reads a Windows security log (CSV), counts failed

logins (Event ID 4625) per source IP, finds the top attacker, and

raises an alert when an IP has more than 10 failures.



\## Result

\- 203.0.113.45 -> 22 failed logins (ALERT: possible brute force)

\- 10.0.0.31 -> 1 failed login (normal)



\## What I learned

\- csv.DictReader reads each row as a dictionary

\- failed.get(ip, 0) + 1 counts without crashing on new IPs

\- max(failed, key=failed.get) finds the top IP



\## Next step

Add time detection: how many failures in how many seconds?

