\# Day 1



Date: 20 December 2026



\## What I did

I opened Event Viewer on my laptop, typed a wrong PIN on purpose, and found the failed logon event in the Security log.



\## What I saw

\- Event ID: 4625

\- Time: 18:09:04

\- Logon Type: 2 (interactive, at the keyboard)

\- Status / Sub Status: 0xC000006D / 0xC0000380



\## What it means

Someone entered a wrong PIN at the keyboard of this laptop.



\## What an analyst would check next

Nothing looks worrying, since it is a single failure on my own laptop. If I saw many failures, I would check how many there were, from which account, at what time, and whether a successful logon (4624) followed.



