#!/usr/bin/env python3
"""djb2_hash - DJB2 and DJB2a string hash functions."""
import argparse, sys

def djb2(data: bytes) -> int:
    h = 5381
    for b in data:
        h = ((h << 5) + h + b) & 0xFFFFFFFF
    return h

def djb2a(data: bytes) -> int:
    h = 5381
    for b in data:
        h = ((h << 5) + h) ^ b
        h &= 0xFFFFFFFF
    return h

def main():
    p = argparse.ArgumentParser(description="DJB2 hash")
    p.add_argument("input", nargs="?")
    p.add_argument("-s", "--string")
    p.add_argument("-a", "--variant", choices=["djb2", "djb2a"], default="djb2")
    args = p.parse_args()
    if args.string: data = args.string.encode()
    elif args.input: data = open(args.input, "rb").read()
    else: data = sys.stdin.buffer.read()
    fn = djb2a if args.variant == "djb2a" else djb2
    print(f"0x{fn(data):08X}")

if __name__ == "__main__":
    main()
