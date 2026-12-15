#!/usr/bin/env python
import sys
sys.stdout.reconfigure(newline="\n", line_buffering=True)

print(f"Number of parameters: {len(sys.argv) - 1}.")