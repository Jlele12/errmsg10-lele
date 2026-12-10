#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins (u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Error 404: motivation not found. Have you tried turning yourself off and on again?"
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
