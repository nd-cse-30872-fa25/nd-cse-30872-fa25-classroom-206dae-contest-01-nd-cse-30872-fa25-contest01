#!/bin/env python3

# Coded by Catherine Healy
# Team Members: Allie Sproul, Charlie Devine
import sys

# Helper function to determine number of buildings that have a view of the sunrise.
def buildings_sunrise_count(buildings):
    num_buildings = 0
    # Use a bool flag to keep track of conditions
    has_sunlight = True
    for i in range(0, len(buildings)):
        for j in range(i, len(buildings)):
            # Boundary conditon- Eastmost building will always be guaranteed to have sunlight
            if (j + 1) == len(buildings):
                break
            # Check if the building will not be able to get sunlight
            elif buildings[i] <= buildings[j+1]:
                has_sunlight = False
                break
        # If passes check, increment
        if (has_sunlight):
            num_buildings += 1
        # Reset flag
        has_sunlight = True

    return num_buildings


# Main function
def main():
    for line in sys.stdin:
        buildings = line.strip()
        buildings = [int(x) for x in line.strip().split()]
        # Call helper
        num_buildings = buildings_sunrise_count(buildings)
        print(num_buildings)

if __name__== '__main__':
    main()
