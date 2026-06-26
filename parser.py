import os


def parse_log_file(file_path):
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found. Run generator.py first!")
        return

    total_lines = 0
    error_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0, "CRITICAL": 0}
    critical_alerts = []

    # read/analyze file
    with open(file_path, "r") as f:
        for line in f:
            total_lines += 1
            for level in error_counts.keys():
                if f"[{level}]" in line:
                    error_counts[level] += 1
                    if level == "CRITICAL":
                        critical_alerts.append(line.strip())

    # print summary
    print(f"\n[+] Analysis complete. Analyzed {total_lines} log entries.")
    print(f"[+] Found {error_counts['CRITICAL']} critical issues. Exporting to Markdown dashboard...")

    # export to dashboard
    report_file = "SYSTEM_HEALTH_REPORT.md"
    with open(report_file, "w") as f_out:
        f_out.write("# 🖥️ System Health Dashboard & Analytics\n\n")
        f_out.write(f"**Status Report Generated:** Automatically compiled from `{file_path}`.\n\n")

        f_out.write("## 📊 Summary Metrics\n")
        f_out.write(f"- **Total Log Entries Scanned:** `{total_lines}`\n")
        for level, count in error_counts.items():
            icon = "ℹ️" if level == "INFO" else "⚠️" if level == "WARNING" else "❌" if level == "ERROR" else "🚨"
            f_out.write(f"- {icon} **{level}:** {count} occurrences\n")

        f_out.write("\n## 🚨 Critical Action Items\n")
        if critical_alerts:
            f_out.write("| Timestamp | Log Level | Incident Message |\n")
            f_out.write("| :--- | :--- | :--- |\n")
            for alert in critical_alerts:
                parts = alert.split("]")
                timestamp = parts[0].replace("[", "")
                message = parts[2].strip()
                f_out.write(f"| {timestamp} | `CRITICAL` | {message} |\n")
        else:
            f.write("✅ **All Clear:** No critical infrastructure errors detected.\n")

    print(f"[✅] Dashboard successfully generated: {report_file}\n")


if __name__ == "__main__":
    parse_log_file("server.log")
