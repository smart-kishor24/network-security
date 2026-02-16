def display_dashboard(stats):
    print("\n🔐 SECURITY DASHBOARD")
    print("=" * 45)
    print(f"Total Logs Processed : {stats['total_logs']}")
    print(f"Unique IPs           : {len(stats['ip_counter'])}")
    print(f"Alerts Generated     : {stats['alerts']}")
    print(f"Critical Alerts      : {stats['critical_alerts']}")
    print(f"Failed Logins        : {stats['failed_logins']}")
    print("\nTop 5 Active IPs:")
    for ip, count in stats["ip_counter"].most_common(5):
        print(f"  {ip} → {count}")
