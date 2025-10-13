#!/usr/bin/env python3

import sys

def bitcoin_heist(bitcoin):
    n = len(bitcoin)
    
    # max value up to computer i - 2 
    prev_prev_max = 0

    # max value up to computer i - 1
    prev_max = 0

    for curr_bc in bitcoin:
        
        # take current bitcoin and add it with max prev prev value 
        take_coins = curr_bc + prev_prev_max
        
        # don't take from current computer if this value is better
        skip_case = prev_max
        
        # where take_coins or skip_case is taken 
        curr_max = max(take_coins, skip_case)   
        
        # current prev max becomes prev prev max
        prev_prev_max = prev_max
        # current max becomes prev max
        prev_max = curr_max

    return prev_max
 

def main():

    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        bitcoin = list(map(int, line.split()))
        result = bitcoin_heist(bitcoin)
        print(result)

if __name__ == '__main__':
    main()

