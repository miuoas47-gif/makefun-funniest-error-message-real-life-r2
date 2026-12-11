#!/usr/bin/env python3
"""Funniest error message for real life.

A polite reflex misfires and the whole system goes down: a social slip
reported as a fatal kernel panic.
"""

import os

LINE = 'KERNEL PANIC: you said "you too" when the waiter said "enjoy your meal".'

print(LINE)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
