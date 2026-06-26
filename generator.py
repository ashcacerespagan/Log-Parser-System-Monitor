import random
import time

log_levels = ["INFO", "INFO", "WARNING", "INFO", "ERROR", "CRITICAL"]
messages = {
    "INFO": ["System check optimal.", "User authenticated successfully.", "Database connection stable."],
    "WARNING": ["Disk usage reaching 85%.", "High latency detected on network interface eth0."],
    "ERROR": ["Failed to write to database.", "API request timed out (504).", "Permission denied for user 'guest'."],
    "CRITICAL": ["Temperature sensor over threshold!", "Kernel panic averted.", "Out of memory error."]
}

with open("server.log", "w") as f:
    for i in range(100):  # Creates 100 lines of logs
        level = random.choice(log_levels)
        msg = random.choice(messages[level])
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] [{level}] {msg}\n")

print("Created server.log with 100 entries.")