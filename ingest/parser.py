import re
from datetime import datetime

def parse_run_time(filename: str) -> datetime:
    m = re.search(r"_(\d{8})_(\d{4})", filename)
    if not m:
        raise ValueError(f"Invalid filename: {filename}")

    date, time = m.groups()
    return datetime.strptime(date + time, "%Y%m%d%H%M")
