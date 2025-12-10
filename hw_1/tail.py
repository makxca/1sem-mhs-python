#!/usr/bin/env python3
import sys

def tailFile(filename, linesNum):
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
            return lines[-linesNum:] if len(lines) >= linesNum else lines
    except Exception as e:
        print(f"tail: error reading '{filename}': {e}", file=sys.stderr)
        return None

def tail_stdin(linesNum):
    lines = sys.stdin.readlines()
    return lines[-linesNum:] if len(lines) >= linesNum else lines

def main():
    filenames = sys.argv[1:]
    
    if not filenames:
        lines = tail_stdin(17)
        for line in lines:
            print(line, end='')
    else:
        showFileNames = len(filenames) > 1
        for i, filename in enumerate(filenames):
            if showFileNames:
                if i > 0:
                    print()
                print(f"==> {filename} <==")
            lines = tailFile(filename, 10)
            if lines is not None:
                for line in lines:
                    print(line, end='')


if __name__ == '__main__':
    main()
