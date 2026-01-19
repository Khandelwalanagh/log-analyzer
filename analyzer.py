from collections import defaultdict
from datetime import datetime

LOG_FILE = "sample.log"
THRESHOLD = 3

def analyze_logs():
    failed_attempts = defaultdict(int)

    with open(LOG_FILE, "r") as file:
        for line in file:
            line_lower = line.lower()

            if "failed" in line_lower and "login" in line_lower:
                parts = line.strip().split()
                ip = parts[-1]   # last word is IP
                failed_attempts[ip] += 1

    return failed_attempts

def generate_report(results):
    report = []
    report.append("LOG FILE SECURITY ANALYSIS REPORT")
    report.append("=" * 40)
    report.append(f"Analysis Date: {datetime.now()}\n")

    suspicious_found = False

    for ip, count in results.items():
        if count >= THRESHOLD:
            suspicious_found = True
            report.append(f"Suspicious IP Detected: {ip}")
            report.append(f"Failed Login Attempts: {count}\n")

    if not suspicious_found:
        report.append("No suspicious login activity detected.")

    return "\n".join(report)

def main():
    results = analyze_logs()
    report = generate_report(results)

    with open("report.txt", "w") as file:
        file.write(report)

    print("Log analysis complete. Report saved as report.txt")

if __name__ == "__main__":
    main()
