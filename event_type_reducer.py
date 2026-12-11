#!/usr/bin/env python3
import sys

current_type = None
current_count = 0

for line in sys.stdin:
    event_type, count = line.strip().split("\t")
    count = int(count)

    if event_type == current_type:
        current_count += count
    else:
        if current_type is not None:
            print(f"{current_type}\t{current_count}")

        current_type = event_type
        current_count = count

if current_type is not None:
    print(f"{current_type}\t{current_count}")
