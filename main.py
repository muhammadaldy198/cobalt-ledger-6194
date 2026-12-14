#!/usr/bin/env python3
"""Friday Force-Push Excuses - Entry for make.fun bounty"""

import os

EXCUSE = "I thought main was the scratch branch when I force-pushed on Friday; only my confidence level was sandboxed."

OUTPUT_DIR = "/output"

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    
    print(EXCUSE)

if __name__ == "__main__":
    main()
