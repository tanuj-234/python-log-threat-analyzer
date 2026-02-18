failed_attempts = {}

with open("sample_log.txt", "r") as file:
    for line in file:
        parts = line.split()

        ip = parts[0]
        status_code = parts[-2]

        if status_code == "401":
            if ip in failed_attempts:
                failed_attempts[ip] += 1
            else:
                failed_attempts[ip] = 1

print("\n==============================")
print("   APACHE LOG ANALYSIS REPORT")
print("==============================\n")

total_failed = sum(failed_attempts.values())
print(f"Total Failed Login Attempts: {total_failed}\n")

print("Suspicious IP Addresses:")
print("------------------------------")

threshold = 3
found = False
sorted_ips = sorted(failed_attempts.items(), key=lambda x: x[1], reverse=True)

for ip, count in sorted_ips:
    if count >= threshold:
        print(f"[ALERT] {ip} - {count} failed attempts")
        found = True

if not found:
    print("No suspicious activity detected.")

print("------------------------------")