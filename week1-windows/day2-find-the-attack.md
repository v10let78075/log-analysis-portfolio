\# Day 2: Finding a brute force attack in a log



Date: 20 December 2026



\## What I did

I read a practice Windows Security log and looked for the attack.



\## What I saw

* Suspicious IP: 203.0.113.45
* Failed logins (4625): 22 in 1 minute 23 seconds (02:14:05 to 02:15:28)
* Logon Type: 10 (Remote Desktop, RDP)
* Successful login (4624): time 02:15:33, account administrator
* After that: 4672 (admin privileges assigned), 4720 (new account created: svc\_backup2), 1102 (security log cleared)



\## What it means

The attacker guessed the password with brute force, logged in over RDP, took admin power, created a hidden backdoor account, then deleted the logs to hide their traces.





\## What I would do as an analyst

I would disable the administrator account and the new svc\_backup2 account. Block the attacker's IP at the firewall. If needed, isolate the machine from the network.

then, tell the team lead right away.

I will then check other copies of the logs, such as a SIEM or a log server, to see everything they did.

At last, I will remove the backdoor account, reset passwords, and check what else the attacker changed.



\## What I learned

I learned how to spot a brute force attack in a log: many 4625 events from one IP, then a 4624, then privilege and account events. I also learned that attackers clear logs (1102) to hide what they did.

