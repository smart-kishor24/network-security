import os
import json
import logging
from collections import Counter
from modules.log_parser import parse_log_line
from modules.rule_engine import RuleEngine
from modules.dashboard import display_dashboard
from modules.reporter import generate_report

# Logging setup
logging.basicConfig(level=logging.INFO)

alert_logger = logging.getLogger("alerts")
critical_logger = logging.getLogger("critical")

alert_logger.addHandler(logging.FileHandler("logs/alerts.log"))
critical_logger.addHandler(logging.FileHandler("logs/critical_alerts.log"))

# Load configuration
with open("config.json") as f:
    config = json.load(f)

engine = RuleEngine(config)

stats = {
    "total_logs": 0,
    "alerts": 0,
    "critical_alerts": 0,
    "failed_logins": 0,
    "ip_counter": Counter()
}

suspicious_ips = set()

# Read log files
for log_file in os.listdir("network_logs"):
    with open(os.path.join("network_logs", log_file)) as f:
        for line in f:
            log = parse_log_line(line)
            if not log:
                continue

            stats["total_logs"] += 1
            stats["ip_counter"][log["src_ip"]] += 1

            if log["status"] == 401:
                stats["failed_logins"] += 1

            alerts = engine.evaluate(log)

            for severity, message in alerts:
                stats["alerts"] += 1
                suspicious_ips.add(log["src_ip"])

                if severity == "CRITICAL":
                    stats["critical_alerts"] += 1
                    critical_logger.critical(
                        f"{log['timestamp']} {log['src_ip']} {message}"
                    )
                else:
                    alert_logger.warning(
                        f"{log['timestamp']} {log['src_ip']} {message}"
                    )

# Output
display_dashboard(stats)
generate_report(stats, suspicious_ips)
