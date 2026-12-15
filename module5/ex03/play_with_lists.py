#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

original = [2, 8, 9, 48, 8, 22, -12, 2]
new_set = set()

for number in original:
    if number > 5:
        new_set.add(number + 2)

print(original)
print(new_set)