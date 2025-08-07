import re
import json
from collections import Counter

log_file = "/var/log/nginx/access.log"

# Regex for Nginx log
log_pattern = re.compile(r'(?P<ip>\d+\.\d+\.\d+\.\d+).*\[(?P<time>[^\]]+)\] "(?P<request>[^"]+)"')

ips = Counter()
paths = Counter()

with open(log_file, "r") as f:
    for line in f:
        match = log_pattern.search(line)
        if match:
            ip = match.group("ip")
            request = match.group("request").split(" ")
            path = request[1] if len(request) > 1 else "unknown"

            ips[ip] += 1
            paths[path] += 1

# Print to terminal
print("Top 5 IPs:")
for ip, count in ips.most_common(5):
    print(f"{ip} - {count} requests")

print("\nTop 5 Paths:")
for path, count in paths.most_common(5):
    print(f"{path} - {count} requests")

# Save to summary.txt
with open("summary.txt", "w") as txt:
    txt.write("Top 5 IPs:\n")
    for ip, count in ips.most_common(5):
        txt.write(f"{ip} - {count} requests\n")
    txt.write("\nTop 5 Paths:\n")
    for path, count in paths.most_common(5):
        txt.write(f"{path} - {count} requests\n")

# Save to summary.json
summary_data = {
    "top_ips": ips.most_common(5),
    "top_paths": paths.most_common(5)
}
with open("summary.json", "w") as jf:
    json.dump(summary_data, jf, indent=4)

