#!/usr/bin/env bash

URL="https://localhost:8443/"
OUTPUT="evidence/blue-green/cutover-requests.csv"

echo "timestamp,http_status,response_time_seconds" > "$OUTPUT"

echo "Starting continuous HTTPS monitoring..."

for i in $(seq 1 600); do
    TIMESTAMP=$(date '+%Y-%m-%dT%H:%M:%S.%3N%z')

    if RESULT=$(curl -k -sS -o /dev/null \
        --connect-timeout 2 --max-time 5 \
        -w '%{http_code},%{time_total}' "$URL" 2>/dev/null); then
        :
    else
        RESULT="000,0"
    fi

    echo "$TIMESTAMP,$RESULT" | tee -a "$OUTPUT"
    sleep 0.25
done

echo "Monitoring completed."
echo "Evidence saved: $OUTPUT"

echo "===== REQUEST SUMMARY ====="
awk -F, '
NR > 1 {
    total++
    if ($2 == "200") successful++
    else failed++
}
END {
    printf "Total: %d\nSuccessful: %d\nFailed: %d\n", total, successful, failed
}' "$OUTPUT"
