# Log-Analyzer

This log analyzer reads and counts failed login attempts. It will alert you on a username 5 or more failed attempt which is useful for security purposes in case someone was trying to brute force login on someone's account.

## How it works
- reads logs
- finds FAILED lines
- counts per user
- flags 5 or more

## How to run it
```
python analyzer.py
```

## Sample output
```
Log analyzer starting
Failed logins per user:
admin 6
mlee 1
jsmith 1
Suspicious user:
ALERT: admin had 6 failed logins
```

## what I learned
- How to use python to use "If" to find FAILED line and used .split to pull out the username while also using a dictionary to count the number of failed attempts.
- python is case sensitive so Sample_log.txt caused me to get and (FileNotFoundError) so when I adjusted it to sample_log.txt the command was executed
- Also how to read Error messages: Print vs print (name error), forgetting failed_counts = {} (name error), using = where it didn't belong (syntax error).
- Many failed logins in such a small amount of time can mean someone is trying to spam passwords to gain unauthorized access to someones account.
- How to use Git and Github to write a code in code space, while also updating my progress of my codes completions through source controls and making sure they sync. Also learned the process of code writing workflow.

## Future improvements
- be able to spot simple error messages before running the code and program something with a little more capability. Maybe by tracing IP addresses to catch password spraying.
