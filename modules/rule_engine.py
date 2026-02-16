from collections import defaultdict, deque
from datetime import timedelta

class RuleEngine:
    def __init__(self, config):
        self.config = config
        self.failed_logins = defaultdict(deque)
        self.traffic = defaultdict(deque)

    def evaluate(self, log):
        alerts = []
        ip = log["src_ip"]
        ts = log["timestamp"]

        # Brute Force Detection
        if log["status"] == 401:
            self.failed_logins[ip].append(ts)
            window = timedelta(seconds=self.config["failed_login_window_seconds"])

            while self.failed_logins[ip] and ts - self.failed_logins[ip][0] > window:
                self.failed_logins[ip].popleft()

            if len(self.failed_logins[ip]) > self.config["failed_login_threshold"]:
                alerts.append(("CRITICAL", "Brute Force Attack"))

        # Blacklisted IP
        if ip in self.config["blacklisted_ips"]:
            alerts.append(("CRITICAL", "Blacklisted IP Access"))

        # Traffic Spike Detection
        self.traffic[ip].append(ts)
        spike_window = timedelta(seconds=self.config["traffic_spike_window_seconds"])

        while self.traffic[ip] and ts - self.traffic[ip][0] > spike_window:
            self.traffic[ip].popleft()

        if len(self.traffic[ip]) > self.config["traffic_spike_threshold"]:
            alerts.append(("CRITICAL", "High Traffic Spike"))

        # Unauthorized Endpoint
        for endpoint in self.config["restricted_endpoints"]:
            if endpoint in log["request"]:
                alerts.append(("MEDIUM", "Unauthorized Access Attempt"))

        return alerts
