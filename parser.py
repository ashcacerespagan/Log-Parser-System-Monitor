import os
import re
import datetime
import time
import tkinter as tk
from tkinter import filedialog, messagebox


def parse_log_file(file_path):
    # Start performance timer
    start_time = time.perf_counter()

    total_lines = 0
    corrupt_lines_count = 0
    error_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0, "CRITICAL": 0}
    critical_alerts = []
    corrupt_lines = []

    log_pattern = re.compile(r"^\[(.*?)\]\s+\[(.*?)\]\s+(.*)$")

    with open(file_path, "r") as f:
        for line in f:
            total_lines += 1
            cleaned_line = line.strip()

            # Skip pure empty lines
            if not cleaned_line:
                continue

            match = log_pattern.match(cleaned_line)
            if match:
                timestamp, level, message = match.groups()
                if level in error_counts:
                    error_counts[level] += 1
                    if level == "CRITICAL":
                        critical_alerts.append({"timestamp": timestamp, "message": message})
            else:
                # Capture line as corrupt if it fails regex validation
                corrupt_lines_count += 1
                corrupt_lines.append(f"Line {total_lines}: {cleaned_line}")

    # Calculate execution time in milliseconds
    execution_time_ms = (time.perf_counter() - start_time) * 1000
    output_directory = os.path.dirname(file_path)

    # Write corrupt entries log if issues exist
    if corrupt_lines:
        corrupt_log_file = os.path.join(output_directory, "corrupt_entries.log")
        with open(corrupt_log_file, "w") as f_corrupt:
            f_corrupt.write(f"Audit Log: Corrupt lines detected in {os.path.basename(file_path)}\n")
            f_corrupt.write("=" * 60 + "\n")
            for entry in corrupt_lines:
                f_corrupt.write(f"{entry}\n")

    # Generate files and pass telemetry data
    generate_markdown_dashboard(output_directory, file_path, total_lines, error_counts, critical_alerts,
                                corrupt_lines_count, execution_time_ms)
    save_to_history(output_directory, file_path, total_lines, error_counts, corrupt_lines_count, execution_time_ms)

    return total_lines, error_counts, corrupt_lines_count, execution_time_ms


def save_to_history(output_dir, file_path, total_lines, error_counts, corrupt_count, duration):
    history_file = os.path.join(output_dir, "history_log.txt")
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    file_name = os.path.basename(file_path)

    with open(history_file, "a") as h:
        h.write(f"[{timestamp}] Analyzed file: {file_name}\n")
        h.write(f"    Path: {file_path}\n")
        h.write(f"    Performance -> Scanned: {total_lines} lines in {duration:.2f} ms\n")
        h.write(f"    Data Integrity -> Corrupt Lines Quarantined: {corrupt_count}\n")
        h.write(
            f"    Metrics -> INFO: {error_counts['INFO']} | WARNING: {error_counts['WARNING']} | ERROR: {error_counts['ERROR']} | CRITICAL: {error_counts['CRITICAL']}\n")
        h.write("-" * 60 + "\n")


def generate_markdown_dashboard(output_dir, file_path, total_lines, error_counts, critical_alerts, corrupt_count,
                                duration):
    report_file = os.path.join(output_dir, "SYSTEM_HEALTH_REPORT.md")
    with open(report_file, "w") as f_out:
        f_out.write("# System Health Dashboard and Analytics\n\n")
        f_out.write(f"Last File Evaluated: {file_path}\n")
        f_out.write(f"Pipeline Execution Speed: {duration:.2f} ms\n\n")

        f_out.write("## Summary Metrics\n")
        f_out.write(f"- Total Log Entries Scanned: {total_lines}\n")
        f_out.write(f"- Corrupt Log Entries Quarantined: {corrupt_count}\n")
        for level, count in error_counts.items():
            f_out.write(f"- {level}: {count} occurrences\n")

        f_out.write("\n## Critical Action Items\n")
        if critical_alerts:
            f_out.write("| Timestamp | Log Level | Incident Message |\n")
            f_out.write("| :--- | :--- | :--- |\n")
            for alert in critical_alerts:
                f_out.write(f"| {alert['timestamp']} | CRITICAL | {alert['message']} |\n")
        else:
            f_out.write("All Clear: No critical infrastructure errors detected.\n")


def select_and_run():
    file_selected = filedialog.askopenfilename(
        title="Select a Log File",
        filetypes=[("Log Files", "*.log"), ("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    if file_selected:
        try:
            total, counts, corrupt, duration = parse_log_file(file_selected)

            status_label.config(text=f"Analysis Complete for: {os.path.basename(file_selected)}", fg="black")
            results_text.config(state=tk.NORMAL)
            results_text.delete("1.0", tk.END)
            results_text.insert(tk.END, f"Total Lines: {total}\n")
            results_text.insert(tk.END, f"Execution Time: {duration:.2f} ms\n")
            results_text.insert(tk.END, f"Corrupt Lines Quarantined: {corrupt}\n\n")
            results_text.insert(tk.END, f"Critical: {counts['CRITICAL']}\n")
            results_text.insert(tk.END, f"Errors: {counts['ERROR']}\n")
            results_text.insert(tk.END, f"Warnings: {counts['WARNING']}\n")
            results_text.insert(tk.END, f"Info: {counts['INFO']}\n\n")
            results_text.insert(tk.END, "Outputs saved alongside source file.")
            results_text.config(state=tk.DISABLED)

            messagebox.showinfo("Success", f"Log file parsed successfully in {duration:.2f} ms.")
        except Exception as e:
            messagebox.showerror("Error", f"Could not process file:\n{str(e)}")


root = tk.Tk()
root.title("System Log Analyzer Tool")
root.geometry("450x380")
root.resizable(False, False)

title_label = tk.Label(root, text="Log Analyzer Pipeline", font=("Arial", 16, "bold"))
title_label.pack(pady=15)

select_btn = tk.Button(root, text="Choose and Parse Log File", font=("Arial", 12), command=select_and_run)
select_btn.pack(pady=10)

status_label = tk.Label(root, text="Awaiting log file import...", font=("Arial", 10, "italic"), fg="gray")
status_label.pack(pady=5)

results_text = tk.Text(root, height=10, width=50, font=("Courier", 10))
results_text.insert(tk.END, "Run an analysis to view metrics here.")
results_text.config(state=tk.DISABLED)
results_text.pack(pady=10)

root.mainloop()