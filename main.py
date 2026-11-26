"""It Was 99 Percent Done: one-line entry for make.fun.

The program writes exactly one line - the drafted winning line for the 'One Line, No Deadline Met' bounty - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 82 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'It was 99 percent done for six weeks, and the last 1 percent had its own deadline.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
