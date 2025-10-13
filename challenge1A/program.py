#!/usr/bin/env python3

import sys

def sunrise(heights):
    sunview = 1 # building on east will always be able to see the sunrise

    max_height = heights[-1] # grab height of East building
    
    # iterate from the end of the list of heights
    for i in range(len(heights)-2, -1, -1):
        curr_height = heights[i]

        if curr_height > max_height:
            sunview += 1
            max_height = curr_height
    
    return sunview 

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        heights = list(map(int, line.split()))
        sunview = sunrise(heights)
        print(sunview)

if __name__ == '__main__':
    main()

