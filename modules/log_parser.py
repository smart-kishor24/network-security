import re
from datetime import datetime

LOG_PATTERN = re.compile(
    r'(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+'
    r'(?P<src_ip>[\d.]+)\s+'
    r'(?P<dest_ip>[\d.]+)\s+'
    r'(?P<request>\S+)\s+'
    r'(?P<status>\d{3})\s*'
    r'(?P<user>\S+)?'
)

def parse_log_line(line):
    match = LOG_PATTERN.match(line)
    if not match:
        return None

    data = match.groupdict()
    data["timestamp"] = datetime.strptime(data["timestamp"], "%Y-%m-%d %H:%M:%S")
    data["status"] = int(data["status"])
    return data
