#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

for row in reader:
    if len(row) == 5 and row[0] != "event_id":
        event_id, student_id, event_type, department, event_time = row

        if event_type == "check-in" and event_time > "08:15:00":
            print(f"{event_id}\t{student_id}\t{department}\t{event_time}")
