#!/usr/bin/env python3

import sys

def iso(l: list)->bool:
    s = l[0]
    t = l[1]
    if len(s) != len(t):
        return False
    seen = {}
    for i in range(len(s)):
        if s[i] in seen:
            if seen[s[i]] != t[i]:  
                return False
        else:
            seen[s[i]] = t[i]
    return True

def main():
    for line in sys.stdin:
        line = line.split()
        if not line:
            continue
        work = iso(line)
        if work:
            print(f"Isomorphic")
        else:
            print(f"Not Isomorphic")

if __name__=="__main__":
    main()