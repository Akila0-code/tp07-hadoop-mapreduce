#!/usr/bin/env python3
import sys
import csv

reader = csv.reader(sys.stdin)

next(reader, None)

for row in reader:
    if len(row) == 5:
        event_id, student_id, event_type, department, event_time = row

        if event_type == "check-in":
            print(f"{department}\t1")
