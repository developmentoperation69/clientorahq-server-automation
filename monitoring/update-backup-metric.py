#!/usr/bin/env python3

import re
import os
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

LOG_FILE = Path.home() / "clientorahq-self-hosting/backups/logs/encrypted-backup.log"
OUTPUT_FILE = Path(__file__).parent / "node-exporter/textfile-collector/backup.prom"

pattern = re.compile(
    r'^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) PKT\] '
    r'Encrypted backup completed successfully\.$'
)

timestamp = 0

if LOG_FILE.exists():
    for line in LOG_FILE.read_text().splitlines():
        match = pattern.match(line)
        if match:
            dt = datetime.strptime(
                match.group(1), "%Y-%m-%d %H:%M:%S"
            ).replace(tzinfo=ZoneInfo("Asia/Karachi"))
            timestamp = int(dt.timestamp())

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

tmp_file = OUTPUT_FILE.with_suffix(".prom.tmp")
tmp_file.write_text(
    "# HELP backup_last_success_timestamp_seconds Unix timestamp of latest successful encrypted backup.\n"
    "# TYPE backup_last_success_timestamp_seconds gauge\n"
    f"backup_last_success_timestamp_seconds {timestamp}\n"
)
os.chmod(tmp_file, 0o644)
tmp_file.replace(OUTPUT_FILE)

print(f"Backup timestamp exported: {timestamp}")
print(f"Metric file: {OUTPUT_FILE}")
