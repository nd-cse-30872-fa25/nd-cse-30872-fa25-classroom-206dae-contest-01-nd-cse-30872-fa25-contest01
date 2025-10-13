#!/usr/bin/env python3
import sys

# challenge 1A: views of sunrise

def check_height(line):

    queue = []
    for i in line:
        while queue and queue[-1] <= i:
            queue.pop()
        queue.append(i)
    
    return len(queue)

def main():
    
    # process input
    for line in sys.stdin:
        line = line.strip()
        line = list(map(int, line.split()))
    
    # print results
        ans = check_height(line)
        print(ans)

if __name__ == "__main__":
    main()

