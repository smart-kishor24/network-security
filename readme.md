Enterprise Network Log Analyzer & Security Event Detection Automation


📖 Project Overview

The Enterprise Network Log Analyzer is a Python-based security automation system designed to parse, analyze, and detect suspicious activities from enterprise network log files.

This project helps organizations identify potential security threats such as:

Unauthorized access attempts

Brute-force login attacks

Suspicious IP activity

Multiple failed authentication attempts

Abnormal traffic patterns

The system generates automated alerts and detailed security reports to assist security teams in proactive threat detection.

🎯 Objectives

Parse multiple types of network log files (e.g., firewall, server, authentication logs)

Detect suspicious patterns using predefined rule-based logic

Generate structured security alerts

Produce automated security reports

Improve enterprise-level security monitoring

🏗️ Project Structure

network_security/
│── network_logs/
│── output/
│   ├── reports/
│── logs/
│   ├── alerts.log
│   ├── critical_alerts.log
│── config.json
│── main.py
│── modules/
│   ├── log_parser.py
│   ├── rule_engine.py
│   ├── reporter.py
│   ├── dashboard.py

⚙️ Technologies Used

Python 3.x

Regular Expressions (Regex)

Pandas (for data handling)

Logging module

OS module

JSON module

🔍 Module Description
1️⃣ log_parser.py

Reads and parses different log formats.

Extracts key fields such as timestamp, IP address, status code, and user information.

Converts raw logs into structured data format.

2️⃣ rule_engine.py

Contains predefined detection rules.

Identifies:

Multiple failed login attempts

Repeated access from suspicious IPs

Unauthorized access patterns

Flags suspicious events.

3️⃣ alert_generator.py

Generates alerts when suspicious activities are detected.

Alerts can be printed to console or saved to file.

4️⃣ report_generator.py

Creates a detailed security report.

Includes:

Total events analyzed

Number of suspicious activities

Type of detected threats

Stores report inside /reports folder.

5️⃣ main.py

Entry point of the application.

Integrates all modules.

Executes full workflow from parsing → detection → alert → report generation.

🚀 Installation & Setup
Step 1: Clone the Repository
git clonehttps://github.com/smart-kishor24/network-security.git
cd enterprise-network-log-analyzer

Step 2: Install Dependencies
pip install -r requirements.txt

Step 3: Run the Project
python src/main.py

🛡️ Detection Rules Implemented

🔴 More than 5 failed login attempts from same IP within short time

🔴 Access attempts to restricted resources

🔴 Repeated requests from blacklisted IPs

🔴 Suspicious login attempts outside business hours

📊 Sample Output
Alert Example:
[ALERT] Multiple failed login attempts detected from IP: 192.168.1.25

Report Summary:
Total Logs Analyzed: 1500
Suspicious Events Detected: 12
Brute Force Attempts: 5
Unauthorized Access Attempts: 3
Suspicious IP Activity: 4

📈 Future Enhancements

Integration with SIEM tools

Real-time log monitoring

Email/SMS alert system

Machine Learning-based anomaly detection

Dashboard visualization using Streamlit or Flask

🎓 Use Cases

Enterprise Security Monitoring

SOC (Security Operations Center) automation

Academic Cybersecurity Projects

Network Administration Tools

👨‍💻 Author

Your Name:
N S S KISHOR GUPTA