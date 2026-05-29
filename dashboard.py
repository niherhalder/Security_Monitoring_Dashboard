# Import required libraries
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt


# Input and output file names
input_file = "security_logs.txt"
report_file = "dashboard_report.txt"


# Dictionary to store count of each severity level
severity_counts = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0,
    "FAILED": 0
}


# List to store parsed log records
log_records = []


try:
    # Open and read the security log file
    with open(input_file, "r") as file:
        lines = file.readlines()

    # Process each log line
    for line in lines:

        # Split line into parts using spaces
        parts = line.split()

        # Ensure the log line has enough parts
        if len(parts) >= 3:

            # Extract log details
            date = parts[0]
            time = parts[1]
            severity = parts[2].upper()

            # Join remaining parts as log message
            message = " ".join(parts[3:])

            # Count severity occurrences
            if severity in severity_counts:
                severity_counts[severity] += 1

            # Store log information in dictionary format
            log_records.append({
                "Date": date,
                "Time": time,
                "Severity": severity,
                "Message": message
            })

    # Convert log records into a pandas DataFrame
    df = pd.DataFrame(log_records)

    # Calculate total security-related issues
    total_issues = (
        severity_counts["WARNING"]
        + severity_counts["ERROR"]
        + severity_counts["FAILED"]
    )

    # Create report content
    report = f"""
=====================================
 Security Monitoring Dashboard Report
=====================================

Generated: {datetime.now()}

Total Logs Analyzed: {len(lines)}
Total Issues Detected: {total_issues}

Severity Count:
INFO: {severity_counts["INFO"]}
WARNING: {severity_counts["WARNING"]}
ERROR: {severity_counts["ERROR"]}
FAILED: {severity_counts["FAILED"]}

Risk Summary:
"""

    # Determine risk level based on issue count
    if total_issues == 0:
        report += "Risk Level: LOW\n"

    elif total_issues <= 3:
        report += "Risk Level: MEDIUM\n"

    else:
        report += "Risk Level: HIGH\n"

    # Write generated report into text file
    with open(report_file, "w") as file:
        file.write(report)

    # Print report in terminal
    print(report)

    # -----------------------------
    # Generate Bar Chart
    # -----------------------------

    plt.figure()

    # Create bar chart for severity counts
    plt.bar(
        severity_counts.keys(),
        severity_counts.values()
    )

    # Add chart labels and title
    plt.title("Security Log Severity Counts")
    plt.xlabel("Severity")
    plt.ylabel("Count")

    # Save bar chart image
    plt.savefig("dashboard_chart.png")


    # -----------------------------
    # Generate Pie Chart
    # -----------------------------

    plt.figure()

    # Create pie chart for severity distribution
    plt.pie(
        severity_counts.values(),
        labels=severity_counts.keys(),
        autopct="%1.1f%%"
    )

    # Add pie chart title
    plt.title("Security Log Severity Distribution")

    # Save pie chart image
    plt.savefig("pie_chart.png")


    # Display successful execution message
    print("Dashboard charts generated successfully.")
    print("Saved files:")
    print("- dashboard_report.txt")
    print("- dashboard_chart.png")
    print("- pie_chart.png")


# Handle missing log file error
except FileNotFoundError:
    print("security_logs.txt file not found.")


# Handle unexpected program errors
except Exception as e:
    print(f"An error occurred: {e}")

