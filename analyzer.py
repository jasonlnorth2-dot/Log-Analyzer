# log analyzer
# reads a login file and flags users with too many failed logins

# plan:
# 1. open login file.
# 2. read it one line at a time.
# 3. if a line says "failed", find the username on that line.
# 4. count the failures for each username.
# 5. Print any user with 5 or more failures as suspicious

print ("Log analyzer starting")

failed_counts ={}
ip_counts ={}

with open ("sample_log.txt") as log_file:
    for line in log_file:
        if "FAILED" in line:
            parts = line.split()
            username =parts[3].replace("user=", "")
            failed_counts[username] = failed_counts.get(username, 0) + 1
            ip = parts[4].replace("ip=", "")
            ip_counts[ip] = ip_counts.get(ip, 0) + 1

print("Failed logins per user:")
for username in failed_counts:
    print(username, failed_counts[username])

print("Suspicious user:")
for username in failed_counts:  
    if failed_counts[username] >= 5:
        print ("ALERT:", username, "had", failed_counts[username], "failed logins")

print("Suspicious IPs:")
for ip in ip_counts:
    if ip_counts[ip] >= 5:
        print("ALERT:", ip, "had", ip_counts[ip], "failed logins")