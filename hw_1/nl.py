#!/usr/bin/env python3
import sys


def number_lines(input):
    lineNum = 1
    for line in input:
        print(f"{lineNum:6}\t{line}", end='')
        lineNum += 1


def main():
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        try:
            with open(filename, 'r') as file:
                number_lines(file)
        except Exception as e:
            print(f"nl.py: {filename}: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        number_lines(sys.stdin)


if __name__ == "__main__":
    main()
