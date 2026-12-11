#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) == 5 and row[0] != "event_id":
        event_type = row[2]
        print(f"{event_type}\t1")

