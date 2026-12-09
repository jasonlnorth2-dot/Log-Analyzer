# log analyzer
# reads a login file and flags users with too many failed logins

# plan:
# 1. open login file.
# 2. read it one line at a time.
# 3. if a line says "failed", fine the username on that file.
# 4. count the failures for each username.
# 5. Print any user with 5 or more failures as suspicious

print ("Log analyzer starting")

with open ("sample_log.txt") as log_file:
    for line in log_file:
        if "FAILED" in line:
            print(line.strip())