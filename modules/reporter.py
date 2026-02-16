from datetime import datetime
from pathlib import Path

def generate_report(stats, suspicious_ips):
    date = datetime.now().strftime("%Y-%m-%d")
    report_file = Path("output/reports") / f"security_report_{date}.txt"

    with open(report_file, "w") as f:
        f.write("DAILY SECURITY REPORT\n")
        f.write("=" * 45 + "\n")
        f.write(f"Total Logs Processed : {stats['total_logs']}\n")
        f.write(f"Alerts Generated     : {stats['alerts']}\n")
        f.write(f"Critical Alerts      : {stats['critical_alerts']}\n\n")

        f.write("Suspicious IPs:\n")
        for ip in suspicious_ips:
            f.write(f"- {ip}\n")

    print(f"\n📄 Report saved: {report_file}")
