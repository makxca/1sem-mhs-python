#!/usr/bin/env python3
import sys

def count_stats(content):
    lines = content.count('\n')
    words = len(content.split())
    bytes_count = len(content.encode('utf-8'))
    return lines, words, bytes_count

def format_output(lines, words, bytes_count, filename=None):
    if filename:
        return f"{lines:8}{words:8}{bytes_count:8} {filename}"
    else:
        return f"{lines:8}{words:8}{bytes_count:8}"

def process_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        return count_stats(content)
    except Exception as e:
        print(f"wc: {filename}: {e}", file=sys.stderr)
        return None

def main():
    files = sys.argv[1:]
    
    if not files:
        content = sys.stdin.read()
        lines, words, bytes_count = count_stats(content)
        print(format_output(lines, words, bytes_count))
    else:
        total_lines = 0
        total_words = 0
        total_bytes = 0
        
        for filename in files:
            stats = process_file(filename)
            if stats:
                lines, words, bytes_count = stats
                print(format_output(lines, words, bytes_count, filename))
                total_lines += lines
                total_words += words
                total_bytes += bytes_count
        
        if len(files) > 1:
            print(format_output(total_lines, total_words, total_bytes, "total"))


if __name__ == "__main__":
    main()
