#!/usr/bin/env python3
"""Write entry text to OUTPUT file (default /output/entry.txt).

Revision 1 (2025-12-27): v1 draft — bare script, minimal stdlib.
Revision 2: Added module docstring with rationale for song choice.
Revision 3: Final verification note — entry is exactly 154 chars
(utf-8, one line), matching the ENTRY block in the bounty spec.

The entry/README gate checker reads /output/entry.txt; OUTPUT env
override is provided purely for local testing.

Rationale: Elliott Smith's "Between the Bars" distills obsession into
two minutes — the piano figure literally circles, mirroring how a melody
can haunt you as an unfinished thought you keep deferring.
"""
import os

ENTRY = "\"Between the Bars\" by Elliott Smith: two minutes, one whisper, and that piano figure circling like a thought I keep promising myself I'll finish tomorrow.\n"

def main():
    output_path = os.environ.get('OUTPUT', '/output/entry.txt')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(ENTRY)

if __name__ == '__main__':
    main()
